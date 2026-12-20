# BIM-SALABIM

**Smart-Standard Architecture & Lifecycle Autopilot for Built-Environment Intelligence Management**

> **Bayangkan sebuah meja kerja digital untuk proyek bangunan.** Di satu tempat, ide, sketsa, model bangunan, data ukuran, pekerjaan struktur dan instalasi, gambar kerja, perhitungan jumlah material, pemeriksaan, revisi, sampai dokumen serah-terima nantinya dapat saling terhubung.

BIM-SALABIM adalah **Evidence-Driven AI Engineering & Development Platform** dengan AEC / BIM / Built Environment Engineering sebagai domain unggulan pertama. Platform ini dirancang untuk memahami, merancang, membangun, mengintegrasikan, menguji, memverifikasi, dan mengembangkan sistem teknologi dengan bukti yang dapat ditelusuri.

Dua lini produk spesialis pertamanya adalah **BIM-SALABIM Archi** untuk arsitektur, BIM, geometri, dan konstruksi; serta **BIM-SALABIM Sysdev** untuk pengembangan software dan sistem. Keduanya berbagi fondasi platform dan lapisan kecerdasan kolektif, tetapi mempertahankan model data, mesin domain, workflow, dan kriteria penerimaan yang berbeda. AI Systems Engineering (AIE) menjadi kapabilitas lintas-produk, bukan otomatis produk ketiga.

Bahasa sederhananya: Archi membantu mengembangkan sistem informasi bangunan, sedangkan Sysdev membantu merancang dan mengembangkan software serta sistem teknologi. Pengalaman, pola engineering, keberhasilan, dan kegagalan keduanya dapat saling memperkaya melalui pertukaran pengetahuan yang menyimpan provenance dan evidence. Pola dari satu domain tetap harus diuji oleh domain penerima sebelum dianggap tervalidasi.

Untuk domain BIM, BIM-SALABIM tetap ingin menjadi **ruang kerja digital yang menghubungkan gambar bangunan dengan informasi di balik gambar tersebut**. Tujuannya bukan sekadar membuat bangunan terlihat bagus di layar, tetapi menjaga agar bentuk, ukuran, bahan, komponen, perhitungan, dan dokumen proyek tetap saling berkaitan.

**Current stage: engineering documentation baseline established; an executable PBPI reference prototype is now under validation. The native BIM application is not yet implemented.**

The repository contains a merged documentation/governance baseline plus a separate source-asset synchronization proposal. It is not yet an implemented BIM application.

The repository also contains a bounded Project Brief & Planning Intelligence (PBPI) reference prototype. It exercises the planning data model, WT-01 workflow compilation, dependency-aware scheduling, resource/cost evidence checks and BIM-IR gateway contracts. It is not a native BIM application, production AIIL integration, or an accepted production technology choice. The Notion roadmap and Delivery Register remain authoritative for product scope and delivery state.
---

## Project Brief & Planning Intelligence (PBPI)

GOV-01 mengarahkan pengembangan PBPD, BPPE, schedule/resource/cost intelligence, dan Planning-to-BIM. Repository kini memuat **reference prototype v0.1.0** untuk menguji kontrak dan alur deterministik. Prototype membangun candidate WBS WT-01, dependency graph, skenario jadwal relatif, pemeriksaan kapasitas resource, estimasi biaya berbasis sumber, persistence lokal SQLite, impact analysis, serta BIM-IR proposal/gateway contract.

**Batas yang berlaku:** AIIL multimodal runtime, integrasi ke native BIM authoring engine, production PBPD storage, real project pilot, dan independent acceptance belum tersedia. Tanpa BIM adapter, gateway harus mengembalikan `NOT_DISPATCHED`; itu bukan keberhasilan eksekusi. Baca [arsitektur PBPI](docs/architecture/project-brief-planning-intelligence-v0.1.md) dan [cara menjalankan reference prototype](prototypes/project-planning-intelligence/README.md).

---

## ⚠️ Baca ini sebelum mencoba memasang

**BIM-SALABIM belum tersedia sebagai aplikasi yang siap dipasang atau dijalankan.**

Repositori GitHub ini saat ini berisi kerangka proyek dan dokumentasi engineering. Kode aplikasi, antarmuka pengguna, mesin pemodelan, paket pemasangan, serta perintah untuk menjalankan aplikasi **belum tersedia atau belum ditetapkan**.

| Pertanyaan | Kondisi yang benar saat ini |
| --- | --- |
| Apakah aplikasinya sudah bisa diunduh dan dipasang? | **Belum.** Belum ada installer atau paket aplikasi. |
| Apakah sudah bisa dipakai untuk menggambar atau membuat model bangunan? | **Belum.** Fitur aplikasi belum diimplementasikan dan diverifikasi. |
| Apakah sudah ada antarmuka aplikasi yang bisa dibuka? | Belum ada antarmuka aplikasi yang dapat digunakan. |
| Apakah bahasa pemrograman dan teknologi utamanya sudah dipilih? | Belum. Python hanya dipakai untuk reference prototype PBPI; stack produksi masih menunggu evaluasi dan keputusan arsitektur. |
| Apakah AI sudah bisa menerima perintah lalu membuat model BIM? | Belum. Itu masih rancangan kemampuan masa depan. |
| Apa yang bisa dilakukan sekarang? | Mengunduh repositori, membaca dokumentasi, mempelajari rancangan, dan mengikuti perkembangan proyek. |

Jadi, petunjuk pemasangan di bawah ini adalah **cara mengambil berkas repositori untuk dibaca**, bukan cara memasang aplikasi BIM-SALABIM. Jangan mencari-cari perintah instalasi seperti npm install, pip install, atau docker compose up: proyek belum memiliki paket aplikasi yang bisa dijalankan dengan perintah tersebut.

Status ini mengikuti pembacaan repositori dan dokumentasi proyek pada **18 Desember 2026**. Roadmap produk lengkap masih berstatus rancangan; instruksi GOV-01 mengotorisasi work package reference prototype PBPI, bukan membekukan seluruh roadmap atau menerima aplikasi produksi.

---

## 1. Apa itu BIM-SALABIM?

### Mulai dari analogi sederhana

Bayangkan seseorang sedang membangun sebuah rumah.

Biasanya informasi proyek tersebar di banyak tempat: gambar denah di satu berkas, gambar struktur di berkas lain, daftar pintu dan jendela di tabel, perhitungan material di lembar kerja, sementara perubahan desain dibahas melalui pesan atau rapat.

Akibatnya, ketika satu dinding dipindahkan, seseorang harus memeriksa lagi apakah luas ruangan, posisi pintu, jalur instalasi, gambar kerja, dan perhitungan material ikut berubah. Kalau ada satu bagian tertinggal, dokumen proyek bisa saling bertentangan.

BIM-SALABIM ingin mengatasi masalah itu dengan pendekatan **satu proyek digital yang menyimpan bentuk bangunan sekaligus informasi tentang setiap bagiannya**.

Contohnya:

- Dinding bukan hanya garis atau bidang di layar. Dinding juga memiliki ukuran, jenis, ketebalan, bahan, lokasi, dan hubungan dengan ruang lain.
- Pintu bukan hanya gambar simbol pintu. Pintu memiliki ukuran, tipe, bahan, posisi, dan informasi pemasangan.
- Ruangan bukan hanya area kosong. Ruangan memiliki nama, luas, fungsi, batas, dan hubungan dengan elemen bangunan di dalamnya.

Dengan begitu, gambar, model, daftar komponen, jadwal, dan perhitungan nantinya dapat dibuat dari data proyek yang saling terhubung, bukan disusun sebagai berkas-berkas yang berjalan sendiri-sendiri.

### Bedanya gambar biasa, CAD, dan BIM

| Istilah | Penjelasan mudah |
| --- | --- |
| Product definition | Documented in Notion; roadmap remains draft |
| Canonical GitHub repository | Established: this repository |
| Engineering source baseline | Initial commit exists; application source baseline not yet established |
| Technology stack | Not selected |
| BIM domain model | Not accepted |
| Reference hardware and benchmark | Not accepted / not run |
| Application build and runtime | Not implemented / not verified |
| GitHub Actions files | Four workflow files observed; three push-triggered examples failed at checkout, one manual-only; no valid product CI established |
| Product acceptance | Not reached |
| Production deployment | Not evidenced; Azure template job skipped |
| Gambar 2D | Seperti gambar denah di atas kertas: menunjukkan bentuk dan ukuran dari sudut pandang tertentu. |
| Model 3D | Seperti maket digital: bangunan dapat dilihat dari berbagai arah. |
| CAD | Perangkat bantu untuk menggambar atau merancang secara digital. |
| BIM | Model bangunan yang juga menyimpan informasi terstruktur tentang elemen, ukuran, bahan, fungsi, dan hubungan antarbagian. |
| OpenBIM | Cara bertukar informasi BIM menggunakan standar dan format terbuka agar data dapat digunakan oleh perangkat lunak yang berbeda, selama fitur dan formatnya didukung. |

**Intinya:** model 3D menunjukkan seperti apa bentuk bangunannya. BIM juga berusaha menjelaskan apa saja bagian bangunan itu, terbuat dari apa, berapa ukurannya, dan bagaimana bagian-bagiannya saling berhubungan.

### Mengapa memakai AI?

Dalam rancangan BIM-SALABIM, AI bertindak seperti penerjemah dan asisten yang membantu memahami kebutuhan pengguna.

Misalnya, pengguna menulis:

> Saya ingin merancang rumah dua lantai di lahan 8 × 12 meter, memiliki tiga kamar tidur, ruang keluarga terbuka, dapur, dua kamar mandi, area cuci, dan tempat parkir satu mobil. Saya menyukai gaya tropis modern dan ingin beberapa pilihan yang hemat biaya.

AI nantinya diharapkan dapat membantu menyusun kebutuhan tersebut menjadi daftar ruang, batasan desain, pertanyaan yang masih perlu dijawab, dan beberapa usulan konsep.

Namun ada pembagian tugas yang sangat penting:

- **AI membantu memahami, menjelaskan, menyarankan, dan menyiapkan perubahan.**
- **Mesin pemodelan dan perhitungan teknik menangani pekerjaan yang harus dihitung dan diperiksa secara konsisten.**
- **Manusia yang kompeten tetap memeriksa dan menyetujui keputusan teknik serta hasil yang berdampak penting.**

AI bukan pengganti insinyur, arsitek, pemeriksa standar, atau persetujuan dari pihak berwenang. Jawaban AI juga bukan bukti bahwa ukuran, struktur, instalasi, biaya, atau kepatuhan terhadap peraturan sudah benar.

---

## 2. Apa yang ingin dibantu oleh BIM-SALABIM?

Berikut adalah gambaran kemampuan yang **dituju dalam pengembangan**, bukan daftar fitur yang sudah tersedia saat ini.

| Kebutuhan | Gambaran kemampuan yang direncanakan |
| --- | --- |
| Memulai proyek dari ide | Pengguna dapat menjelaskan kebutuhan bangunan dengan bahasa sehari-hari. |
| Memahami sketsa atau gambar | Sistem diharapkan dapat membantu membaca sketsa, foto, gambar, atau dokumen dan menunjukkan bagian yang masih meragukan. |
| Membuat rancangan | Kebutuhan proyek diterjemahkan menjadi data dan usulan model yang dapat diperiksa serta diubah. |
| Mengembangkan model | Pekerjaan dapat berkembang dari bentuk sederhana menjadi model arsitektur yang lebih rinci. |
| Menggabungkan disiplin | Informasi arsitektur, struktur, sipil, dan MEP dapat dikoordinasikan sesuai sumber dan kebutuhan proyek. |
| Membuat dokumen | Gambar kerja, daftar komponen, jadwal, dan keluaran proyek diharapkan berasal dari data model yang terhubung. |
| Menghitung kuantitas | Jumlah pekerjaan dan material diharapkan dapat ditelusuri kembali ke elemen model atau dasar perhitungan yang jelas. |
| Memeriksa kualitas | Sistem diharapkan membantu memeriksa konsistensi data dan persyaratan proyek dengan sumber standar yang relevan. |
| Mengelola perubahan | Pengguna dapat melihat bagian yang terdampak ketika desain direvisi. |
| Menyimpan riwayat | Sumber, revisi, hasil pemeriksaan, dan persetujuan dapat ditelusuri. |

Kemampuan-kemampuan tersebut masih harus melalui pemilihan teknologi, implementasi, pengujian, dan penerimaan. Jangan menganggap tabel ini sebagai jaminan bahwa setiap format berkas atau jenis perhitungan sudah didukung.

---

## 3. Gambaran perjalanan sebuah proyek bangunan

Dokumentasi produk menggunakan alur kerja utama bernama **WT-01: Integrated End-to-End Building Project Workflow**.

Bayangkan WT-01 seperti perjalanan membangun sebuah rumah dari kertas kosong sampai dokumen akhir siap diserahkan. Perjalanannya direncanakan sebagai berikut:

| Tahap | Apa yang dikerjakan? | Hasil yang diharapkan |
| --- | --- | --- |
| 1. Ide dan pembahasan awal | Mengumpulkan kebutuhan, tujuan, masalah, dan pilihan desain. | Ringkasan kebutuhan proyek. |
| 2. Informasi lokasi | Memeriksa kondisi lahan, lingkungan, iklim, aturan yang berlaku, dan batasan proyek. | Dasar perencanaan yang jelas. |
| 3. Sketsa dan konsep | Mencoba beberapa ide, denah awal, bentuk massa bangunan, dan alternatif. | Pilihan konsep yang dapat dibandingkan. |
| 4. Model dasar | Menyusun ruang, lantai, dinding, bukaan, dan bentuk bangunan sederhana. | Model awal serta daftar ruang dan luas. |
| 5. Model arsitektur rinci | Mengembangkan pintu, jendela, atap, tangga, fasad, material, dan detail. | Model arsitektur yang lebih lengkap. |
| 6. Struktur dan pekerjaan sipil | Menangani fondasi, kolom, balok, pelat, kondisi lahan, drainase, dan pekerjaan luar sesuai lingkup proyek. | Data atau model struktur dan sipil beserta dasar perhitungannya. |
| 7. Instalasi bangunan (MEP) | Menyusun sistem listrik, pencahayaan, air bersih, sanitasi, ventilasi, tata udara, proteksi kebakaran, dan sistem lain yang diperlukan. | Model, diagram, dan daftar peralatan instalasi. |
| 8. Interior dan eksterior | Menata ruang dalam, furnitur, finishing, material, lanskap, dan area luar. | Rancangan interior dan eksterior. |
| 9. Koordinasi | Menggabungkan model dari berbagai bidang dan mencari benturan atau masalah hubungan antarbagian. | Model gabungan dan daftar masalah yang perlu diselesaikan. |
| 10. Gambar kerja | Menyiapkan denah, tampak, potongan, detail, ukuran, anotasi, dan lembar gambar. | Paket gambar yang terhubung dengan revisi model. |
| 11. Kuantitas dan biaya | Menghitung jumlah pekerjaan, menyusun BOQ/RAB, dan menelusuri dasar harga. | Daftar kuantitas dan ringkasan biaya dengan sumber yang dapat diperiksa. |
| 12. Pemeriksaan dan penyiapan hasil | Memeriksa persyaratan, standar, spesifikasi, kelengkapan, serta status setiap dokumen. | Laporan pemeriksaan dan paket hasil proyek. |
| 13. Revisi dan serah-terima | Mengelola perubahan, memperbarui dokumen terdampak, serta menyiapkan data akhir bangunan. | Riwayat perubahan dan dokumen serah-terima. |

Urutan di atas adalah **peta alur tujuan produk**, bukan jaminan bahwa seluruh tahap akan otomatis dikerjakan oleh satu aplikasi atau dirilis sekaligus. Struktur, MEP, sipil, dan bidang lain hanya boleh diisi berdasarkan kebutuhan serta sumber proyek yang benar-benar tersedia. Data yang tidak ada harus ditandai sebagai belum tersedia, bukan ditebak.

---

## 4. Cara mengambil dan membuka repositori saat ini

Untuk saat ini, yang dapat diambil adalah **dokumen dan kerangka engineering proyek**.

### Pilihan A — Cara paling mudah: unduh ZIP

Tidak perlu memasang Git untuk pilihan ini.

1. Buka halaman [repository BIM-SALABIM di GitHub](https://github.com/hsaidno-cpu/BIM-SALABIM).
2. Tekan tombol **Code**.
3. Pilih **Download ZIP**.
4. Setelah unduhan selesai, buka berkas ZIP tersebut.
5. Ekstrak atau keluarkan isinya ke folder komputer.
6. Buka folder hasil ekstraksi.
7. Buka berkas README.md dengan browser, editor teks, atau aplikasi pembaca Markdown.

Setelah langkah ini, Anda bisa membaca dokumentasi proyek secara lokal. **Ini belum memasang aplikasi BIM-SALABIM.**

### Pilihan B — Mengambil repositori dengan Git

Gunakan cara ini bila Anda ingin mengambil pembaruan repositori melalui terminal.

1. Pasang Git dari [situs resmi Git](https://git-scm.com/downloads).
2. Buka Terminal, PowerShell, atau Command Prompt.
3. Jalankan perintah berikut:

    git clone https://github.com/hsaidno-cpu/BIM-SALABIM.git

4. Masuk ke folder proyek:

    cd BIM-SALABIM

5. Buka folder tersebut menggunakan editor teks atau editor kode yang Anda miliki.

Untuk mengambil perubahan terbaru dari cabang utama ketika Anda sudah berada di cabang main, jalankan:

    git pull origin main

**Yang diperlukan untuk membaca repositori:** browser atau aplikasi pembaca teks. Git hanya diperlukan untuk cara pengambilan dan pembaruan repositori melalui terminal. Tidak diperlukan Python, Node.js, Docker, atau mesin BIM untuk sekadar membaca dokumen yang tersedia.

---

## 5. Cara menggunakan isi repositori saat ini

Karena aplikasi belum tersedia, penggunaan yang bisa dilakukan sekarang adalah mempelajari dokumen proyek.

Mulailah dari urutan berikut:

1. **README.md** — halaman pengenalan, status proyek, dan petunjuk awal.
2. **docs/README.md** — peta seluruh dokumentasi engineering.
3. **docs/architecture/status-baseline.md** — melihat bagian arsitektur mana yang masih berupa usulan.
4. **docs/roadmap/baseline.md** — memahami tahapan pengembangan P0 sampai P7 dan syarat sebelum masuk implementasi.
5. **docs/workflows/WT-01.md** — membaca alur proyek bangunan dari ide sampai serah-terima.
6. **docs/governance/source-of-truth.md** — memahami hubungan dokumentasi Notion dengan kode dan riwayat GitHub.
7. **docs/source-registry/notion-source-registry.md** — menemukan dokumen sumber yang menjadi dasar rancangan.

Anda dapat membuka setiap berkas dengan menekan tautannya pada bagian [peta dokumentasi](docs/README.md).

### Contoh cara kerja aplikasi di masa depan

Ketika aplikasi sudah benar-benar dibuat, alur yang diharapkan kira-kira seperti ini:

1. Pengguna membuat proyek baru.
2. Pengguna menjelaskan bangunan yang ingin dirancang.
3. Sistem menyusun kebutuhan menjadi daftar yang mudah diperiksa.
4. Sistem menanyakan informasi penting yang belum jelas, misalnya ukuran lahan, lokasi, jumlah lantai, atau batas biaya.
5. Sistem menampilkan usulan konsep dan hal-hal yang masih berupa asumsi.
6. Pengguna memeriksa dan menyetujui arah rancangan.
7. Mesin pemodelan dan perhitungan yang sesuai mengerjakan bagian teknis.
8. Sistem menampilkan hasil, pemeriksaan, dan bagian yang belum terpenuhi.
9. Pengguna atau tenaga ahli meninjau hasil sebelum hasil digunakan untuk tujuan resmi atau pekerjaan konstruksi.

Contoh perintah rumah dua lantai pada bagian sebelumnya hanya menggambarkan **pengalaman yang ingin dibangun**. Saat ini belum ada aplikasi yang dapat menerima perintah tersebut dan menghasilkan model.

---

## 6. Peta jalan pengembangan

Pengembangan direncanakan berlangsung bertahap. Ibarat membangun rumah, fondasi dan ukuran harus disepakati terlebih dahulu sebelum memasang atap dan mengecat dinding.

| Tahap | Fokus pengembangan | Analogi sederhana |
| --- | --- | --- |
| P0 — Penemuan kebutuhan dan fondasi | Memastikan kebutuhan pengguna, perangkat acuan, pilihan teknologi, data BIM, sumber standar, dan rancangan arsitektur. | Mengukur lahan, memeriksa kebutuhan, dan menyusun gambar rencana sebelum membangun. |
| P1 — Fondasi aplikasi lokal | Membuat kerangka aplikasi dan dasar proyek BIM yang dapat disimpan serta dipulihkan secara lokal. | Membangun fondasi dan ruang utama. |
| P2 — Gambar 2D dan model 3D terpilih | Mengembangkan alat gambar dan pemodelan awal dengan memperhatikan kinerja komputer. | Membentuk denah dan maket digital. |
| P3 — Pertukaran data OpenBIM | Mengembangkan kemampuan bertukar informasi dengan aplikasi lain menggunakan format dan batas dukungan yang jelas. | Memastikan dokumen dapat dibaca dan dipahami pihak lain. |
| P4 — Keandalan offline dan sinkronisasi pilihan | Memastikan proyek tetap dapat digunakan secara lokal dan perubahan dapat dikelola dengan aman. | Menjaga arsip kerja tetap aman meskipun jaringan terputus. |
| P5 — Kecerdasan standar | Mengelola sumber, edisi, hak penggunaan, dan pemeriksaan standar yang dapat ditelusuri. | Memeriksa aturan berdasarkan buku dan edisi yang benar. |
| P6 — Kuantitas dan pemeriksaan teknik terbatas | Mengembangkan jadwal, kuantitas, BOQ, serta perhitungan yang memiliki batas dan hasil uji jelas. | Menghitung kebutuhan bahan dari data yang dapat diperiksa. |
| P7 — Penyempurnaan dan distribusi | Memperkuat keamanan, pemasangan, pembaruan, kompatibilitas, dokumentasi, dan integrasi pilihan. | Menguji bangunan sebelum diserahkan dan digunakan. |

**Catatan penting:** ini adalah roadmap rancangan, bukan jadwal rilis. Pemilihan teknologi dan pelaksanaan aplikasi masih menunggu bukti, evaluasi, keputusan arsitektur, dan persetujuan yang diperlukan. Tidak ada tanggal peluncuran yang dijanjikan oleh dokumen ini.

---

## 7. Prinsip agar hasilnya tidak menyesatkan

BIM-SALABIM dirancang dengan beberapa prinsip berikut:

- **Data harus bisa ditelusuri.** Ukuran, bahan, harga, standar, dan informasi penting perlu memiliki sumber yang jelas.
- **Perkiraan bukan hasil pengukuran.** Tebakan dari foto atau sketsa tidak boleh disajikan sebagai ukuran pasti.
- **AI bukan pemeriksa akhir.** Hasil AI perlu diperiksa oleh proses teknik yang sesuai dan manusia yang kompeten.
- **Tidak mengarang informasi yang hilang.** Jika gambar struktur, data MEP, atau informasi harga tidak tersedia, kekosongan itu harus diberi tanda.
- **Perubahan harus ikut tercatat.** Ketika desain berubah, dokumen dan perhitungan yang terdampak harus diperiksa kembali.
- **Pertukaran berkas harus jujur.** Jika suatu format atau objek belum didukung, keterbatasan atau kehilangan data harus diberitahukan.
- **Kebutuhan komputer harus dibuktikan.** Istilah hemat sumber daya tidak berarti semua komputer pasti bisa menjalankannya. Kinerja harus diukur pada perangkat acuan yang jelas.

Prinsip ini penting karena gambar yang tampak rapi belum tentu benar secara ukuran, struktur, instalasi, biaya, atau peraturan.

---

## 8. Kamus istilah singkat

| Istilah | Arti dalam bahasa sederhana |
| --- | --- |
| **BIM** | Model informasi bangunan: bentuk bangunan beserta data setiap komponennya. |
| **CAD** | Alat bantu untuk menggambar dan merancang secara digital. |
| **OpenBIM** | Pendekatan pertukaran data BIM dengan standar dan format terbuka. |
| **IFC** | Salah satu format terbuka untuk bertukar informasi model bangunan antarperangkat lunak yang mendukungnya. |
| **MEP** | Mechanical, Electrical, and Plumbing: sistem mekanikal, listrik, dan perpipaan bangunan. |
| **BOQ** | Bill of Quantities: daftar jenis pekerjaan dan jumlah atau volumenya. |
| **RAB** | Rencana Anggaran Biaya: perkiraan atau rencana biaya pekerjaan berdasarkan dasar perhitungan tertentu. |
| **AHSP** | Analisis Harga Satuan Pekerjaan: dasar untuk menghitung kebutuhan sumber daya dan harga satu satuan pekerjaan. |
| **2D** | Gambar dua dimensi, seperti denah, tampak, dan potongan. |
| **3D** | Model tiga dimensi yang memiliki panjang, lebar, dan tinggi. |
| **Model gabungan** | Gabungan model dari beberapa bidang, misalnya arsitektur, struktur, dan MEP, untuk diperiksa bersama. |
| **Offline-first** | Pekerjaan inti dirancang agar dapat berjalan secara lokal tanpa harus selalu terhubung ke internet. |
| **FLOSS** | Free/Libre and Open Source Software: perangkat lunak dengan lisensi yang memberikan hak penggunaan dan pengembangan tertentu. Lisensinya tetap harus diperiksa. |

---

## 9. Dokumentasi dan sumber proyek

Notion dan GitHub memiliki tugas yang berbeda:

- **Notion** adalah tempat utama untuk kebutuhan produk, roadmap, keputusan, catatan pekerjaan, dan indeks bukti.
- **GitHub** adalah tempat utama untuk kode aplikasi, berkas teknis berversi, pengujian, konfigurasi build, dan riwayat perubahan engineering.

Dokumen GitHub merupakan salinan rujukan engineering yang harus tetap ditelusuri ke sumber Notion. Keberadaan suatu dokumen atau usulan arsitektur tidak otomatis berarti fitur sudah dibuat atau disetujui.

Sumber utama proyek:

- [BIM-SALABIM Program Roadmap & Engineering Control Hub](https://app.notion.com/p/42c99868397f81a69f83f5762d80f37e)
- [Master Roadmap, Work Packages & Milestone Gates](https://app.notion.com/p/42c99868397f81d8bbe0d822aa749d8a)
- [Engineering Workflows & SOP Handbook](https://app.notion.com/p/42c99868397f81c89792eb51185b6584)
- [P0.1 User, Workflow & Constraint Discovery Workbook](https://app.notion.com/p/42c99868397f81f6bce6d24b1df4b513)
- [WT-01 Project Reconstruction Evidence File](https://app.notion.com/p/43699868397f814aa269c10213fed34d)
- [AI Interaction & Orchestration Layer (AIIL)](https://app.notion.com/p/43899868397f81ddabcfecf44dc0c3d2) — rancangan interaksi AI.
- [Shared Design Asset Ecosystem (SDAE)](https://app.notion.com/p/43899868397f81f7afded72e3af5b0d7) — rancangan ekosistem aset desain.
- [FLOSS Repository Reuse & Integration Program](https://app.notion.com/p/43899868397f81d7aa3ee925cdf41a7b) — penelitian dan aturan evaluasi perangkat lunak sumber terbuka.

Mulai membaca dokumentasi engineering dari [docs/README.md](docs/README.md).

---

## 10. Berkontribusi dan memberi masukan

Saat ini kontribusi yang paling berguna adalah membantu memperjelas kebutuhan pengguna, alur kerja, sumber data, contoh proyek, dan kriteria keberhasilan.

Sebelum mengusulkan atau mengirim perubahan:

1. Baca [panduan kontribusi](CONTRIBUTING.md).
2. Jelaskan masalah atau kebutuhan yang ingin diperbaiki.
3. Sertakan contoh, sumber, atau bukti yang relevan.
4. Bedakan fakta, asumsi, usulan, dan hal yang belum diketahui.
5. Jangan mengklaim fitur sudah berjalan tanpa bukti implementasi dan pengujian.

Roadmap, keputusan produk, dan status pekerjaan tetap mengikuti tata kelola proyek di Notion.

---

## 11. Lisensi

Repositori ini belum memiliki berkas lisensi yang menetapkan izin penggunaan ulang kode. **Repositori yang dapat dilihat publik tidak otomatis berarti semua isinya bebas disalin, dijual, atau digunakan kembali.** Periksa status lisensi sebelum menggunakan atau mendistribusikan materi dari proyek ini maupun sumber pihak ketiga.

---

**BIM-SALABIM masih dalam tahap membangun fondasi.** Tujuan akhirnya adalah membuat pekerjaan BIM yang rumit terasa lebih mudah digunakan, tanpa mengorbankan ketelitian data, keterlacakan, pemeriksaan teknik, dan kendali manusia.
