CREATE TABLE IF NOT EXISTS absensi_agenda (
  id INT AUTO_INCREMENT PRIMARY KEY,
  agenda VARCHAR(120) NOT NULL,
  nama_anggota VARCHAR(100) NOT NULL,
  nim_enc TEXT NOT NULL,
  status ENUM('Hadir','Izin','Sakit','Alfa') NOT NULL,
  catatan_enc TEXT NOT NULL,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS tugas_pengurus (
  id INT AUTO_INCREMENT PRIMARY KEY,
  judul VARCHAR(140) NOT NULL,
  pic VARCHAR(100) NOT NULL,
  tenggat DATE NOT NULL,
  prioritas ENUM('Tinggi','Sedang','Rendah') NOT NULL,
  status ENUM('To-Do','Dikerjakan','Selesai') NOT NULL,
  instruksi_enc TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS arsip_kegiatan (
  id INT AUTO_INCREMENT PRIMARY KEY,
  kegiatan VARCHAR(140) NOT NULL,
  tanggal DATE NOT NULL,
  kategori ENUM('LPJ','Notulensi','Proposal','Dokumentasi') NOT NULL,
  penyimpanan ENUM('MySQL','Google Drive') NOT NULL,
  tautan_enc TEXT NOT NULL
);
