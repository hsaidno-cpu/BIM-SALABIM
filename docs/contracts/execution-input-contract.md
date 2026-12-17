# BIM-SALABIM Execution Input Contract

**Snapshot:** 2026-12-17  
**Source:** [Kontrak Input Eksekusi BIM-SALABIM](https://app.notion.com/p/42c99868397f8159a859e3809a076a77)  
**Records:** 27  

> This is a versioned snapshot, not a replacement for the canonical Notion contract database. It defines input metadata, not real credentials or secret values.

## Field index

| Technical code | Variable | Group | Required | Sensitive | Missing-value rule | Source |
| --- | --- | --- | --- | --- | --- | --- |
| `PROJECT\_ID` | Identitas Program | Identitas Program | YES | NO | Minta Bukti atau Input | Notion |
| `APPROVAL` | Status Persetujuan | Roadmap dan Tata Kelola | YES | NO | Tahan Pekerjaan | Keputusan GOV-01 |
| `ROADMAP\_REVISION` | Revisi Roadmap | Roadmap dan Tata Kelola | YES | NO | Tahan Pekerjaan | Notion |
| `ROADMAP\_ID` | Identitas Roadmap | Roadmap dan Tata Kelola | YES | NO | Minta Bukti atau Input | Notion |
| `HOST\_PROFILE` | Profil Host | Identitas Host | YES | YES | Tandai UNKNOWN | HSO/HSMART |
| `HOST\_MODE` | Mode Host | Identitas Host | YES | NO | Minta Bukti atau Input | HSO/HSMART |
| `WORK\_ITEM\_ID` | ID Work Item | Pekerjaan dan Cakupan | YES | NO | Tahan Pekerjaan | Notion |
| `TASK\_MODE` | Mode Tugas | Pekerjaan dan Cakupan | YES | NO | Minta Bukti atau Input | Pengguna |
| `SCOPE\_OUT` | Cakupan Dikecualikan | Pekerjaan dan Cakupan | YES | NO | Minta Bukti atau Input | Pengguna |
| `OBJECTIVE` | Tujuan Terukur | Pekerjaan dan Cakupan | YES | NO | Minta Bukti atau Input | Pengguna |
| `SCOPE\_IN` | Cakupan Termasuk | Pekerjaan dan Cakupan | YES | NO | Tahan Pekerjaan | Pengguna |
| `INPUTS` | Bahan Masukan dan Evidence | Repositori dan Sumber | YES | NO | Minta Bukti atau Input | GitHub |
| `REPOSITORY` | Repositori Kanonik | Repositori dan Sumber | YES | NO | Tahan Pekerjaan | GitHub |
| `BASELINE` | Baseline Sumber | Repositori dan Sumber | YES | NO | Tahan Pekerjaan | GitHub |
| `HARDWARE\_CLASS` | Kelas Hardware | Lingkungan dan Perangkat | YES | NO | Minta Bukti atau Input | Lingkungan Eksekusi |
| `ENVIRONMENT` | Lingkungan Eksekusi | Lingkungan dan Perangkat | YES | NO | Minta Bukti atau Input | Lingkungan Eksekusi |
| `LICENSE\_CONTEXT` | Konteks Lisensi | Standar dan Lisensi | YES | NO | Tahan Pekerjaan | GitHub |
| `STANDARDS\_CONTEXT` | Konteks Standar | Standar dan Lisensi | NO | NO | Tandai UNKNOWN | Standar Resmi |
| `DEPENDENCIES` | Dependensi | Ketergantungan dan Hak Akses | YES | NO | Tandai UNKNOWN | Notion |
| `PERMISSIONS` | Hak Akses dan Izin | Ketergantungan dan Hak Akses | YES | YES | Tahan Pekerjaan | HSO/HSMART |
| `ROLLBACK` | Rencana Rollback | Ketergantungan dan Hak Akses | YES | NO | Tahan Pekerjaan | GitHub |
| `STOP\_CONDITIONS` | Kondisi Berhenti | Ketergantungan dan Hak Akses | YES | NO | Minta Bukti atau Input | Pengguna |
| `ACCEPTANCE` | Kriteria Penerimaan | Hasil dan Verifikasi | YES | NO | Tahan Pekerjaan | Pengguna |
| `OUTPUTS` | Hasil yang Diharapkan | Hasil dan Verifikasi | YES | NO | Minta Bukti atau Input | Pengguna |
| `VERIFICATION` | Rencana Verifikasi | Hasil dan Verifikasi | YES | NO | Minta Bukti atau Input | HSAR |
| `DOCUMENTATION` | Dokumentasi dan Audit | Audit dan Waktu | YES | NO | Minta Bukti atau Input | Notion |
| `AS\_OF` | Waktu Acuan | Audit dan Waktu | YES | NO | Minta Bukti atau Input | Lingkungan Eksekusi |

## Contract definitions

### Identitas Program (`PROJECT\_ID`)

- **Definition:** Identitas tetap untuk produk BIM-SALABIM, yang sebelumnya menggunakan nama kerja FRUGAL BIM. Digunakan untuk mengikat seluruh prompt, work item, evidence dan catatan keputusan ke satu program.
- **Validation:** Harus sama dengan Program ID yang tercatat pada BIM-SALABIM Program Control Hub. Nama produk kanonis adalah BIM-SALABIM; jangan mengubah ID legacy tanpa migrasi identifier terpisah yang terencana dan diverifikasi.
- **Example:** FBIM-PROGRAM-001 (legacy immutable program ID; dipertahankan untuk kesinambungan referensi dan audit).
- **Used by:** P-01, P-02, P-03, P-04, P-05, P-06, P-07, P-08, P-09, P-10
- **Notion source:** https://app.notion.com/p/42c99868397f81b48709fdd5ac129b4e

### Status Persetujuan (`APPROVAL`)

- **Definition:** Otoritas yang harus menyetujui tindakan dan status persetujuan untuk revisi, merge, release, deploy atau perubahan material.
- **Validation:** Persetujuan harus terikat pada tindakan, target, base/head SHA, cakupan dan bukti yang tepat. Persetujuan kedaluwarsa atau stale tidak berlaku.
- **Example:** approver=GOV-01; action\_id=...; status=PENDING/APPROVED/REJECTED/EXPIRED
- **Used by:** P-01, P-03, P-04, P-09, P-10
- **Notion source:** https://app.notion.com/p/42c99868397f81428a09f6a793d8957a

### Revisi Roadmap (`ROADMAP\_REVISION`)

- **Definition:** Nomor revisi roadmap yang tepat, termasuk status persetujuan dan batas perubahan. Setiap pekerjaan harus terikat pada satu revisi.
- **Validation:** Harus cocok dengan revisi yang sedang aktif. Untuk tugas yang memerlukan persetujuan, revisi DRAFT tidak boleh diperlakukan sebagai baseline yang disahkan.
- **Example:** FBIM-RM-0.1.0-DRAFT; sertakan APPROVED atau NOT\_APPROVED sesuai bukti.
- **Used by:** P-01, P-02, P-03, P-04, P-05, P-09, P-10
- **Notion source:** https://app.notion.com/p/42c99868397f8185877bebc43118e33b

### Identitas Roadmap (`ROADMAP\_ID`)

- **Definition:** Identitas roadmap yang sedang menjadi objek pekerjaan. Jangan disamakan dengan ID program atau revisi roadmap.
- **Validation:** Wajib menunjuk satu roadmap yang dapat ditemukan di Notion; jika belum ada ID final, gunakan identitas draft secara eksplisit.
- **Example:** FBIM-RM-0.1.0-DRAFT atau ID roadmap yang disahkan
- **Used by:** P-01, P-03, P-09, P-10
- **Notion source:** https://app.notion.com/p/42c99868397f819ea70ed84cd92632dc

### Profil Host (`HOST\_PROFILE`)

- **Definition:** Identitas host, versi, kemampuan aktual, kebijakan, batas data, tool, runtime dan status izin yang relevan untuk tugas BIM-SALABIM.
- **Validation:** Pisahkan kapabilitas yang benar-benar diuji dari deskripsi katalog. Identitas BIM-SALABIM-PROGRAM hanya label kanonis; jangan menganggap host adapter, konektivitas, permission atau runtime telah diverifikasi. Jangan memasukkan token, password atau credential.
- **Example:** BIM-SALABIM-PROGRAM (former alias: FRUGAL-BIM-PROGRAM); host version \[versi\]; capability profile \[bukti\]. Bila host belum diverifikasi: GENERIC\_UNVERIFIED.
- **Used by:** P-01, P-03
- **Notion source:** https://app.notion.com/p/42c99868397f81a6b8e1e9d40b0a32c2

### Mode Host (`HOST\_MODE`)

- **Definition:** Cara kapabilitas dijalankan pada lingkungan kerja: mandiri atau melalui adapter host yang kompatibilitasnya telah diperiksa.
- **Validation:** Jangan menetapkan OTHER\_HOST\_ADAPTER sebagai aktif tanpa identitas host dan hasil AFSA.
- **Example:** STANDALONE / OTHER\_HOST\_ADAPTER / HOST\_MODE lain yang benar-benar diverifikasi.
- **Used by:** P-01, P-03
- **Notion source:** https://app.notion.com/p/42c99868397f81ad8ceed1d0f5c0e1f9

### ID Work Item (`WORK\_ITEM\_ID`)

- **Definition:** Identitas tugas atau milestone yang sedang dikerjakan dalam Delivery & Milestone Register.
- **Validation:** Harus menunjuk satu record; nama yang mirip tidak cukup untuk mengidentifikasi work item.
- **Example:** FBIM-WI-... atau URL halaman work item Notion yang tepat.
- **Used by:** P-01, P-02, P-03, P-04, P-05, P-09
- **Notion source:** https://app.notion.com/p/42c99868397f81148fe1f1ba5bdcfc08

### Mode Tugas (`TASK\_MODE`)

- **Definition:** Jenis operasi yang diminta agar prompt memilih metode, izin dan hasil yang sesuai.
- **Validation:** Pilih hanya mode yang sesuai tugas. IMPLEMENTASI tidak boleh diasumsikan mengizinkan merge/deploy.
- **Example:** RISET / DESAIN / IMPLEMENTASI / PERBAIKAN / VERIFIKASI / PENERIMAAN / ADAPTASI
- **Used by:** P-01, P-02, P-03, P-04, P-05, P-06, P-07, P-08, P-09, P-10
- **Notion source:** https://app.notion.com/p/42c99868397f813c9368eb5e7e1d01a3

### Cakupan Dikecualikan (`SCOPE\_OUT`)

- **Definition:** Daftar area yang tidak boleh disentuh atau tidak termasuk penerimaan tugas.
- **Validation:** Nyatakan no-touch zones, larangan perubahan dan deferred scope secara eksplisit.
- **Example:** Tidak mengubah API publik; tidak mengubah skema proyek; tidak merge/deploy.
- **Used by:** P-03, P-04
- **Notion source:** https://app.notion.com/p/42c99868397f81ca964ac48576617345

### Tujuan Terukur (`OBJECTIVE`)

- **Definition:** Satu hasil utama yang harus dicapai. Harus dapat dinilai secara objektif dan tidak mencampur beberapa tugas tidak terkait.
- **Validation:** Gunakan kata kerja dan hasil terukur. Hindari tujuan kabur seperti 'tingkatkan kualitas' tanpa ukuran.
- **Example:** Membuktikan create-save-reopen project lokal tanpa jaringan pada build dan OS yang ditentukan.
- **Used by:** P-01, P-03, P-04
- **Notion source:** https://app.notion.com/p/42c99868397f81d3a9dff996a1483050

### Cakupan Termasuk (`SCOPE\_IN`)

- **Definition:** Daftar file, modul, perilaku, dokumen atau skenario yang boleh diubah atau diperiksa.
- **Validation:** Harus spesifik. Gunakan path atau ID tepat jika tersedia.
- **Example:** src/project\_store/; schema v1; test\_project\_[roundtrip.py](http://roundtrip.py)
- **Used by:** P-03, P-04
- **Notion source:** https://app.notion.com/p/42c99868397f81dc8253d36ed511092d

### Bahan Masukan dan Evidence (`INPUTS`)

- **Definition:** Daftar dokumen, schema, file, fixture, hasil sebelumnya dan locator evidence yang diperlukan untuk tugas.
- **Validation:** Setiap sumber harus memiliki locator dan revisi/freshness jika berubah dari waktu ke waktu.
- **Example:** Notion page URL; GitHub path@commit; fixture ID; CI run URL
- **Used by:** P-01, P-02, P-03, P-04, P-05, P-07, P-09, P-10
- **Notion source:** https://app.notion.com/p/42c99868397f8131bf80c43d8a514c0a

### Repositori Kanonik (`REPOSITORY`)

- **Definition:** URL repositori resmi yang menjadi sumber kode atau artefak untuk tugas ini, lengkap dengan pemiliknya.
- **Validation:** Pastikan repositori benar-benar milik/canonical. Jangan memakai fork atau mirror sebagai sumber resmi tanpa alasan dan pencatatan.
- **Example:** [https://github.com/owner/repository](https://github.com/owner/repository)
- **Used by:** P-02, P-03, P-04, P-05
- **Notion source:** https://app.notion.com/p/42c99868397f81788723c58891b7e3fc

### Baseline Sumber (`BASELINE`)

- **Definition:** Branch dan exact base commit SHA yang menjadi titik awal perubahan atau audit.
- **Validation:** SHA harus diverifikasi pada repositori yang benar dan tidak boleh diganti dengan nama branch saja.
- **Example:** branch=main; base\_sha=40-character commit SHA
- **Used by:** P-03, P-04, P-05
- **Notion source:** https://app.notion.com/p/42c99868397f8199815bebcac60aa14f

### Kelas Hardware (`HARDWARE\_CLASS`)

- **Definition:** Kelas perangkat yang menjadi target atau konteks uji. Label kelas harus didukung spesifikasi aktual.
- **Validation:** Kelas saja tidak cukup untuk benchmark; wajib sertakan spesifikasi perangkat yang benar-benar diuji.
- **Example:** Legacy / Low-spec / Standard / Advanced; sertakan CPU, RAM, GPU dan storage.
- **Used by:** P-02, P-03, P-06
- **Notion source:** https://app.notion.com/p/42c99868397f817b8be1f1eec82cfdea

### Lingkungan Eksekusi (`ENVIRONMENT`)

- **Definition:** Konfigurasi runtime dan software tempat tugas atau tes dijalankan.
- **Validation:** Catat versi tepat. Untuk benchmark, sertakan konfigurasi yang memengaruhi performa.
- **Example:** OS/version; runtime; compiler; dependency lock; tool versions; driver
- **Used by:** P-02, P-03, P-04, P-05, P-06
- **Notion source:** https://app.notion.com/p/42c99868397f817f87c0e5e3cf3311b0

### Konteks Lisensi (`LICENSE\_CONTEXT`)

- **Definition:** Status lisensi source/dependency/standards content serta izin penggunaan dan distribusinya.
- **Validation:** Lisensi yang tidak jelas memblokir distribusi. Jangan menganggap open-source software memberi hak menyebarkan dokumen standar.
- **Example:** SPDX identifier; LICENSE file locator; redistribution permission; UNKNOWN\_HOLD
- **Used by:** P-02, P-03, P-04, P-05, P-07
- **Notion source:** https://app.notion.com/p/42c99868397f8114acfaf5c4940a126e

### Konteks Standar (`STANDARDS\_CONTEXT`)

- **Definition:** Konteks yurisdiksi, standar, edisi, jenis proyek dan kondisi penerapan yang terkait dengan tugas.
- **Validation:** Jangan mengarang edisi atau status terbaru. Verifikasi pada penerbit/otoritas resmi sebelum aturan dirilis.
- **Example:** Jurisdiction=Indonesia; Standard ID=...; edition=...; applicability=...
- **Used by:** P-01, P-03, P-07
- **Notion source:** https://app.notion.com/p/42c99868397f81ce8738d6042964c6f8

### Dependensi (`DEPENDENCIES`)

- **Definition:** Work item, package, layanan, schema, resource atau persetujuan prasyarat yang harus tersedia.
- **Validation:** Nyatakan urutan dan status aktual tiap dependensi. Unknown tidak boleh diperlakukan sebagai terpenuhi.
- **Example:** FBIM-WI-...; package@version; gate G1 PASS
- **Used by:** P-01, P-03, P-04, P-09, P-10
- **Notion source:** https://app.notion.com/p/42c99868397f8113a25ef25c72cdfb10

### Hak Akses dan Izin (`PERMISSIONS`)

- **Definition:** Identitas pelaksana, scope akses dan operasi yang secara eksplisit diizinkan pada repositori, host, data dan lingkungan.
- **Validation:** Verifikasi izin sebelum operasi. Jangan memasukkan access token, secret, password atau private key. Catat hanya scope dan receipt verifikasi.
- **Example:** actor=...; repository read/write; operations allowed=...; no credentials
- **Used by:** P-01, P-03, P-04, P-05
- **Notion source:** https://app.notion.com/p/42c99868397f81a8b988e67385982516

### Rencana Rollback (`ROLLBACK`)

- **Definition:** Revisi, backup atau langkah pemulihan yang diketahui aman untuk membatalkan dampak perubahan.
- **Validation:** Jangan mengklaim rollback tersedia jika belum diuji atau belum ada artefak baseline aman.
- **Example:** prior commit SHA; backup ID; restore procedure; validation after rollback
- **Used by:** P-02, P-03, P-04, P-07, P-08, P-10
- **Notion source:** https://app.notion.com/p/42c99868397f81c9996bd50844bee074

### Kondisi Berhenti (`STOP\_CONDITIONS`)

- **Definition:** Pemicu wajib untuk menghentikan tugas, misalnya kewenangan hilang, konflik lisensi, risiko keamanan atau potensi kehilangan data.
- **Validation:** Harus ditetapkan sebelum eksekusi dan tidak boleh dilewati hanya untuk mengejar milestone.
- **Example:** Missing authorization; unlicensed standards text; production-data risk; integrity failure
- **Used by:** P-01, P-03, P-04, P-05, P-06, P-07, P-08, P-09, P-10
- **Notion source:** https://app.notion.com/p/42c99868397f81f49e50f97a1562b076

### Kriteria Penerimaan (`ACCEPTANCE`)

- **Definition:** Kondisi terukur untuk menyatakan hasil memenuhi kebutuhan. Kriteria ditetapkan sebelum pelaksanaan tes.
- **Validation:** Jangan membuat kriteria setelah melihat hasil hanya agar hasil terlihat lulus. Sertakan threshold/toleransi bila relevan.
- **Example:** Semua skenario round-trip yang diwajibkan berhasil pada fixture X dengan integritas ID/relasi.
- **Used by:** P-01, P-03, P-04, P-06, P-07, P-08, P-09
- **Notion source:** https://app.notion.com/p/42c99868397f8105bb2fe925b8dd46d3

### Hasil yang Diharapkan (`OUTPUTS`)

- **Definition:** Artefak akhir yang harus dihasilkan, termasuk lokasi, format dan versi.
- **Validation:** Setiap output harus punya bentuk yang dapat diperiksa dan lokasi penyimpanan yang diharapkan.
- **Example:** [PRD.md](http://PRD.md); [ADR-001.md](http://ADR-001.md); source changes; test report; package artifact
- **Used by:** P-01, P-02, P-03, P-04, P-05, P-06, P-07, P-08, P-09
- **Notion source:** https://app.notion.com/p/42c99868397f811d9997cb5b38e60684

### Rencana Verifikasi (`VERIFICATION`)

- **Definition:** Siapa/apa yang menjalankan pengujian, perintah, fixture, hasil yang diharapkan dan bentuk evidence.
- **Validation:** Rencana tes bukan hasil tes. Catat terpisah NOT\_RUN, PASS, FAIL atau BLOCKED.
- **Example:** executor=...; command=...; fixture=...; expected=...; receipt=...
- **Used by:** P-02, P-03, P-04, P-05, P-06, P-07, P-08, P-09
- **Notion source:** https://app.notion.com/p/42c99868397f8168950adad55fe19a7a

### Dokumentasi dan Audit (`DOCUMENTATION`)

- **Definition:** Lokasi Notion/GitHub dan event record tempat proses, perubahan, keputusan, evidence dan handoff dicatat.
- **Validation:** Baca kembali record setelah menulis untuk memastikan nilai tersimpan. Jika tidak bisa dipersistenkan, tandai NOT\_PERSISTED atau MANUAL\_HANDOFF.
- **Example:** Notion page URL; register row; GitHub PR/commit/CI URL; audit event ID
- **Used by:** P-01, P-03, P-04, P-05, P-06, P-07, P-08, P-09, P-10
- **Notion source:** https://app.notion.com/p/42c99868397f8161ab5dd4d02e7d54e1

### Waktu Acuan (`AS\_OF`)

- **Definition:** Waktu ketika konteks, status atau sumber diperiksa agar freshness dapat dinilai.
- **Validation:** Gunakan timestamp aktual beserta zona waktu. Jangan menebak waktu pemeriksaan atau menggunakan tanggal sistem yang tidak diketahui.
- **Example:** 2026-12-04T20:00\:00+08\:00
- **Used by:** P-01, P-02, P-05, P-06, P-07, P-09, P-10
- **Notion source:** https://app.notion.com/p/42c99868397f8162bfe7d8c49031257c

## Enforcement rules

- Treat an unfilled required value according to its declared missing-value rule; do not fabricate it.
- A missing or stale approval blocks governed work. Approval identity must bind the exact operation, target, SHA, scope, and evidence.
- Never store passwords, access tokens, API keys, or private keys in the input contract or repository snapshots.
- Record an actual environment and exact base SHA for implementation or audit operations.
- Distinguish a verification plan from executed test evidence.
- Keep source, validation rules, and the Notion reference for each field.