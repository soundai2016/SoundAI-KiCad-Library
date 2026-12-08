# SoundAI KiCad Library

[中文](README_CN.md) | English

## SAI101C01

**Multichannel Acoustic Sensing Processor for Physical AI**

SAI101C01 is a low-power multicore RISC processor integrating an audio processing unit, on-chip memory and USB connectivity for acoustic array acquisition, spatial acoustic perception and edge signal processing.

### Key features

| Feature | Specification |
|---|---|
| Processing | Multicore RISC controller and audio processing unit |
| Power | < 0.5 W chip power (datasheet specification) |
| Memory | 256 KB single-cycle SRAM, 1 MB SPI Flash, 8 KB OTP |
| Acoustic interfaces | 4 PDM data lines; 8-microphone design target; 8 I²S channels via external ADC/codec |
| USB | USB 2.0 HS/FS PHY; Device/Host/OTG hardware |
| Peripheral interfaces | I²C, SPI, UART, GPIO |
| Acoustic algorithms | Far-field noise suppression, direction of arrival (DOA), dereverberation, full-duplex AEC and voice trigger; firmware-dependent VAD and beamforming |
| Sensor integration | Microphone arrays, hydrophones via external AFE and synchronous ADC, vibration and environmental sensors |
| Package | QFN-48-EP, 6 × 6 × 0.55 mm nominal, 0.4 mm pitch |

### Applications

Embodied AI and robotics · Unmanned air, ground and marine systems · Spatial acoustic sensing · Smart audio and conferencing · Acoustic-vibration monitoring · Environmental sensing

### Design resources

| Resource | File |
|---|---|
| Datasheet | [English V2.2](datasheets/SAI101C01_Datasheet_V2.2_EN.pdf) · [中文 V2.2](datasheets/SAI101C01_Datasheet_V2.2_CN.pdf) |
| Schematic symbol | [SoundAI.kicad_sym](symbols/SoundAI.kicad_sym) |
| PCB footprint | [QFN-48-EP](footprints/SoundAI.pretty/) |
| 3D model | [STEP](3dmodels/SoundAI.3dshapes/) |
| Pin map | [CSV](reference/SAI101C01_Pin_Map.csv) |
| Land pattern | [PDF](reference/SAI101C01_Land_Pattern.pdf) · [CSV](reference/SAI101C01_Land_Pattern_mm.csv) |

## KiCad installation

1. Download and extract the repository.
2. Open **Preferences → Configure Paths** and set `SOUNDAI_KICAD_DIR` to the repository root.
3. In **Manage Symbol Libraries**, add `symbols/SoundAI.kicad_sym` with nickname `SoundAI`.
4. In **Manage Footprint Libraries**, add `footprints/SoundAI.pretty` with nickname `SoundAI`.
5. Search `SoundAI:SAI101C01` in the schematic editor. Press F8 to update the PCB and Alt+3 to view the 3D model.

## Manufacturer

SoundAI Microchips Limited · Hong Kong, China
