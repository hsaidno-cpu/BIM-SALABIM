# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any, Mapping


class RegistryError(ValueError):
    """Invalid mode/provider identity or binding contract."""


@dataclass(frozen=True)
class ModeRegistry:
    registry_id: str
    status: str
    recommended_default_mode_id: str
    modes: Mapping[str, Mapping[str, Any]]
    providers: Mapping[str, Mapping[str, Any]]

    @classmethod
    def from_documents(
        cls,
        registry_document: Mapping[str, Any],
        provider_documents: list[Mapping[str, Any]] | tuple[Mapping[str, Any], ...] = (),
    ) -> "ModeRegistry":
        if not isinstance(registry_document, Mapping):
            raise RegistryError("Registry document must be an object")
        raw_modes = registry_document.get("modes")
        if not isinstance(raw_modes, list) or not raw_modes:
            raise RegistryError("Registry must contain a non-empty modes array")

        modes: dict[str, dict[str, Any]] = {}
        defaults: list[str] = []
        for index, raw in enumerate(raw_modes):
            if not isinstance(raw, Mapping):
                raise RegistryError(f"Mode at index {index} must be an object")
            mode = deepcopy(dict(raw))
            mode_id = mode.get("mode_id")
            if not isinstance(mode_id, str) or not mode_id.strip():
                raise RegistryError(f"Mode at index {index} has no stable mode_id")
            if mode_id in modes:
                raise RegistryError(f"Duplicate mode_id: {mode_id}")
            binding = mode.get("provider_binding")
            if not isinstance(binding, Mapping):
                raise RegistryError(f"Mode {mode_id} has no provider_binding")
            provider_ids = binding.get("provider_ids")
            if not isinstance(provider_ids, list) or not all(isinstance(x, str) for x in provider_ids):
                raise RegistryError(f"Mode {mode_id} provider_ids must be strings")
            if len(provider_ids) != len(set(provider_ids)):
                raise RegistryError(f"Mode {mode_id} has duplicate provider_ids")
            status = binding.get("status")
            allowed = {"UNSELECTED", "CANDIDATES_ONLY", "BOUND_NOT_VERIFIED", "VERIFIED", "HOST_VERIFIED"}
            if status not in allowed:
                raise RegistryError(f"Mode {mode_id} has unsupported binding status: {status}")
            if status == "UNSELECTED" and provider_ids:
                raise RegistryError(f"Mode {mode_id} cannot bind providers while UNSELECTED")
            if status in {"BOUND_NOT_VERIFIED", "VERIFIED", "HOST_VERIFIED"} and not provider_ids:
                raise RegistryError(f"Mode {mode_id} binding status requires provider_ids")
            if mode.get("recommended_project_default") is True:
                defaults.append(mode_id)
            modes[mode_id] = mode

        if len(defaults) != 1:
            raise RegistryError("Exactly one recommended project default is required")
        default_id = registry_document.get("recommended_project_default_mode_id")
        if default_id != defaults[0] or default_id not in modes:
            raise RegistryError("Default pointer must match the sole recommended mode")

        providers: dict[str, dict[str, Any]] = {}
        for index, raw in enumerate(provider_documents):
            if not isinstance(raw, Mapping):
                raise RegistryError(f"Provider at index {index} must be an object")
            provider = deepcopy(dict(raw))
            provider_id = provider.get("provider_id")
            if not isinstance(provider_id, str) or not provider_id.strip():
                raise RegistryError(f"Provider at index {index} has no provider_id")
            if provider_id in providers:
                raise RegistryError(f"Duplicate provider_id: {provider_id}")
            supported = provider.get("supported_mode_ids")
            if not isinstance(supported, list) or not all(isinstance(x, str) for x in supported):
                raise RegistryError(f"Provider {provider_id} supported_mode_ids must be strings")
            if len(supported) != len(set(supported)):
                raise RegistryError(f"Provider {provider_id} has duplicate supported modes")
            unknown = sorted(set(supported) - set(modes))
            if unknown:
                raise RegistryError(f"Provider {provider_id} references unknown modes: {unknown}")
            providers[provider_id] = provider

        for mode_id, mode in modes.items():
            for provider_id in mode["provider_binding"]["provider_ids"]:
                provider = providers.get(provider_id)
                if provider is None:
                    raise RegistryError(f"Mode {mode_id} binds unknown provider: {provider_id}")
                if mode_id not in provider["supported_mode_ids"]:
                    raise RegistryError(f"Provider {provider_id} does not support bound mode {mode_id}")
        for provider_id, provider in providers.items():
            for mode_id in provider["supported_mode_ids"]:
                if provider_id not in modes[mode_id]["provider_binding"]["provider_ids"]:
                    raise RegistryError(f"Provider {provider_id} claims unbound mode {mode_id}")

        return cls(
            registry_id=str(registry_document.get("registry_id", "")),
            status=str(registry_document.get("status", "PROPOSED")),
            recommended_default_mode_id=default_id,
            modes=modes,
            providers=providers,
        )

    @classmethod
    def load(cls, registry_path: str | Path, provider_paths: list[str | Path] | None = None) -> "ModeRegistry":
        document = json.loads(Path(registry_path).read_text(encoding="utf-8"))
        providers = [json.loads(Path(p).read_text(encoding="utf-8")) for p in (provider_paths or [])]
        return cls.from_documents(document, providers)

    def get_mode(self, mode_id: str) -> Mapping[str, Any] | None:
        return self.modes.get(mode_id)

    def providers_for_mode(self, mode_id: str) -> tuple[Mapping[str, Any], ...]:
        mode = self.get_mode(mode_id)
        if mode is None:
            return ()
        return tuple(self.providers[p] for p in mode["provider_binding"]["provider_ids"] if p in self.providers)
