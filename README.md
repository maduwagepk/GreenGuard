# GreenGuard

**A low-power IoT system for tree failure risk management**, built by team **Perceptrons** for the EN1190 Engineering Design Project, Department of Electronic and Telecommunication Engineering, University of Moratuwa.

<p align="center">
  <img src="docs/media/images/device-on-tree-2.jpeg" alt="GreenGuard device mounted on a tree" width="300">
  <img src="docs/media/images/enclosure.png" alt="Enclosure design" width="300">
</p>

## The problem

Tree and branch failures cause casualties and property damage, especially in bad weather. In Sri Lanka, risk assessment relies mostly on periodic manual inspection, while advanced diagnostic equipment is expensive and needs specialists. GreenGuard helps the people responsible for trees to watch for rapid changes and keep their observations in one place. It assists human assessors rather than replacing them.

## Features

- Continuous monitoring of the tree's lean angle
- Emergency detection when the lean changes by more than 2° within about 30 seconds
- Local visual and audible alarm, latched in hardware so it runs while the microcontroller sleeps
- Remote alerts and data upload over GSM (MQTT over GPRS)
- Web dashboard organised by sites and trees, with or without a linked device
- Risk level (1–4) from visual observations and live tilt data, with manual override

## How it works

![System overview](docs/media/images/system-overview.png)

The device sleeps most of the time. The ADXL345 buffers readings, and the ESP32-S3 wakes about every 2.5 s to average them. Data goes through a Flespi MQTT broker to a server application hosted on Vercel, which stores it in a Firebase Realtime Database. The risk scheme is based on quantitative work from the University of Sri Jayewardenepura.

| Risk level | Upload interval | Alarm |
|:---:|---|:---:|
| 1 (Low) | Once a day | Off |
| 2 (Moderate) | Every 6 hours | Off |
| 3 (High) | Every hour | Off |
| 4 (Extreme) | Every 10 minutes | On |

![Web dashboard](docs/media/images/web-dashboard.jpeg)

## Hardware

| Parameter | Value |
|---|---|
| Microcontroller | ESP32-S3 |
| Accelerometer | ADXL345 (I²C) |
| Communication | SIM800L GSM modem |
| Power | 2 × 18650 Li-ion in parallel (6400 mAh), TP4056 charger |
| Regulation | 2 × XC6206P332MR 3.3 V LDO |
| Alarm circuit | CD4013 flip-flop and TLC555 timer |
| Current draw | 80 mA active, 15 µA deep sleep |
| Estimated battery life | 36.5 days normal, 1.8 days in continuous emergency |
| Enclosure | 188 × 150 × 117 mm, designed for IP65 |

The schematic and PCB were designed in Altium Designer, following JLCPCB manufacturing rules.

<p align="center">
  <img src="docs/media/images/pcb-assembled.jpeg" alt="Assembled PCB" width="400">
  <img src="docs/media/images/pcb-3d-top.jpeg" alt="3D view of the PCB" width="260">
</p>

## Repository structure

```
├── code/              Firmware and server code
├── hardware/
│   ├── altium/        Schematic, PCB and project files
│   ├── gerbers/       Fabrication outputs
│   └── bom/           Bills of materials and costs
├── mechanical/        Enclosure STEP models
├── docs/
│   ├── report/        Final project report
│   ├── proposal/      Project proposals
│   ├── presentations/ Pitch, progress and final slides
│   ├── planning/      Idea analysis, existing solutions, sketches
│   ├── testing/       Test results
│   └── media/         Photos, videos and logos
└── Research/          Reference papers and risk assessment material
```

The full design is described in the [final report](docs/report/Perceptrons_Final_Report.pdf).

## Limitations

- The accelerometer was less sensitive to static tilt than expected.
- Operation depends on 2G network coverage.
- The system has not yet been validated through a field pilot.

## Future work

- Use the ESP32's ultra-low-power co-processor to extend battery life
- Improve environmental protection for long-term outdoor use
- Apply machine learning to long-term data for earlier warnings
- Make the web application more customisable and user-friendly
- Run pilot deployments for testing and validation

## Team

| Member | Main responsibilities |
|---|---|
| Maduwage P.K | Research and planning, enclosure design, firmware and software logic |
| Herath M.H.M.S.N | Firmware, server, communication, PCB design |
| Harsiyan S.A | Circuit design, power analysis, PCB design, hardware debugging |

## Acknowledgements

- Dr. Ajith Pasqual, University of Moratuwa
- Dr. Thilak Chandrathilaka, University of Sri Jayewardenepura
- Ms. Sanduni Alahendra, former researcher, Colombo Municipal Council
- Mr. Ravindra Jayasinghe, Sri Lanka Timber Corporation
- Mr. Thushara Kuruppu, Capital Work and Services Division, University of Moratuwa
- Laboratory staff, Department of Electronic and Telecommunication Engineering
