# XC7Z015 Rev D 六层开发板

这是项目基础资料快照，工程仍在布局布线阶段。

- `current/` 为本地正式分支 e9da0de 对应的立创原理图、BOM、KiCad 板与 3D 模型。该版采用 14 线 YCbCr 4:2:2 HDMI 输入及 SFP 控制扩展器，部分信号尚未接通。
- `full-function-baseline/` 为 d3da1a0 的完整功能原理图和 PCB，保留 96 路 GPIO、24 位 HDMI 输入与 SFP 直接控制，作为全局重排的起点。
- `global-replan/first-round/` 是第一轮布局、引脚和通道规划，内容对应当时的预演。图表和引脚分配属于候选。
- `global-replan/latest-preview/` 是最新 s11v13 布局与扇出试验，包含原生 DRC 结果、GPIO 引脚草案和通道预演数据。供电网络尚未完整连通，高速差分匹配、信号完整性、装配和制造资格尚待验证。该预演的器件与引脚尚未同步至立创原理图及 XDC。

KiCad 文件使用 Backplane KiCad 10.99.0-bp.6 格式。3D 模型位于 `current/04_PCB/RevD/3dmodels/`，引用包含近似模型，具体精度需核对器件手册。工程以 100 mm 内六层板和嘉立创工艺为目标，实际制造能力及免费资格须以下单时条件核实。

本仓库整理的是工程基础资料，保留本地 Git 工程与全部历史试验作为原始记录。
