# robot-apriyana

Repositori monorepo untuk Tugas Praktikum Pendahuluan mata kuliah
Version Control dan DevOps untuk Robotika.

## Struktur

| Folder | Isi |
|--------|-----|
| `hardware/` | skematik, BOM, tautan CAD |
| `firmware/` | low level control (PID) dan unit test |
| `ros2_ws/src/` | paket ROS 2: description, control, navigation, perception |
| `docker/` | lingkungan build yang reproducible |
| `docs/` | arsitektur, ADR, panduan, dokumentasi hardware |
| `.github/workflows/` | definisi pipeline CI |

## Menjalankan unit test

    pip install pytest
    pytest
