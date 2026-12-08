# SoundAI KiCad 器件库

[English](README.md) | 中文

## SAI101C01

**面向物理 AI 的多通道声学感知处理器**

SAI101C01 是一款低功耗多核 RISC 声学感知处理器，集成音频处理单元、片内存储和 USB 接口，面向声学阵列采集、空间声学感知及边缘信号处理。

### 核心特色

| 特性 | 参数 |
|---|---|
| 处理架构 | 多核 RISC 控制器、音频处理单元 |
| 芯片功耗 | < 0.5 W（规格书参数） |
| 片内存储 | 256 KB 单周期 SRAM、1 MB SPI Flash、8 KB OTP |
| 声学接口 | 4 路 PDM 数据线，8 路数字麦克风设计目标；外置 ADC/编解码器接入 8 路 I²S |
| USB 接口 | USB 2.0 高速/全速 PHY，设备/主机/OTG 硬件 |
| 外设接口 | I²C、SPI、UART、GPIO |
| 声学算法 | 远场降噪、声源方向估计（DOA）、去混响、全双工回声消除、语音触发；固件支持 VAD 与波束形成配置 |
| 传感器扩展 | 麦克风阵列、水听器（外置模拟前端及同步 ADC）、振动与环境传感器 |
| 封装 | QFN-48-EP，6 × 6 × 0.55 mm 标称尺寸，0.4 mm 引脚间距 |

### 应用场景

具身智能与机器人、空地海无人系统、空间声学感知、智能音频与会议、声振监测、环境感知。

### 芯片开发资源

| 资源 | 下载 |
|---|---|
| 芯片规格书 | [中文版 V2.2](datasheets/SAI101C01_Datasheet_V2.2_CN.pdf) · [英文版 V2.2](datasheets/SAI101C01_Datasheet_V2.2_EN.pdf) |
| 原理图符号 | [SoundAI.kicad_sym](symbols/SoundAI.kicad_sym) |
| PCB 封装 | [QFN-48-EP](footprints/SoundAI.pretty/) |
| 三维模型 | [STEP](3dmodels/SoundAI.3dshapes/) |
| 引脚定义 | [CSV](reference/SAI101C01_Pin_Map.csv) |
| 焊盘尺寸 | [PDF](reference/SAI101C01_Land_Pattern.pdf) · [CSV](reference/SAI101C01_Land_Pattern_mm.csv) |

## KiCad 安装

1. 下载并解压器件库。
2. 首选项 → 配置路径，设置 `SOUNDAI_KICAD_DIR` 为器件库根目录。
3. 管理符号库，添加 `symbols/SoundAI.kicad_sym`，昵称为 `SoundAI`。
4. 管理封装库，添加 `footprints/SoundAI.pretty`，昵称为 `SoundAI`。
5. 在原理图中搜索 `SoundAI:SAI101C01`，按 F8 更新 PCB，按 Alt+3 查看三维模型。

## 制造商

SoundAI Microchips Limited · 中国香港
