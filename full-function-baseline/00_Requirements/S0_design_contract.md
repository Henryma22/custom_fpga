> **2026-10-21 最新用户指示：第三轮外审有条件通过，允许继续PCB。先完成严格正反面布局（线框/位号/焊盘不重叠、合理间距与归属），内部审查通过后，第一时间修正非横/竖/±45°走线，再继续其余布线。** 外审另要求修正Host PG启动资格逻辑并做初始高、初始低、高低高、残压热启回归；当前Host功能不能标成全部验证通过。保留600KiB早期PL上限、119.08ms冷启动预算、分模式功率限制及样板验收边界。不进行付费投板。

本轮外审原文来自用户附件 `C:/Users/Henry/.codex/attachments/c781a298-dae4-4ca3-b8aa-05c6716937a2/已粘贴的文本.txt`。外审没有发现新增必须大规模重画原理图的硬件问题，允许按有限合同实施；其对Host PG高阻上拉假高的反例成立，控制代码需建立有效供电资格后再累计PG稳定高。不能将TPS2553在1µF测试负载下的tON数值冒充本板30µF输入支路保证上界，也不能把默认禁止Host称为Host可用验证完成。相关修复和真实准入证据单独记录，不覆盖已封存第三轮审核ZIP。

**2026-11-16 PCIe Endpoint视角勘误：** 本文件2026-10-16段的收发方向文字写反，不能按该文字改当前源/PCB。实际插件端应为`A16/A17=FPGA TX0_AC、A21/A22=FPGA TX1_AC；B14/B15=FPGA RX0、B19/B20=FPGA RX1`。当前[VREF原生源网表](../03_Schematic/eco_local_vref_20261114/VREF_native_after_20261115.json)与Backplane J7八脚一致，U1的MGTPTX/RX物理功能也分别接同名TX/RX网；保持当前全部网络和铜。依据为[AMD原厂AC701 UG952 v1.4第37页GTP连接表](https://docs.amd.com/api/khub/documents/9uY8E5K7FZWRB1nL_I4sRg/content)：Endpoint MGTPTX→P1.A16/A17（经AC）、MGTPRX→P1.B14/B15。此处仅借鉴CEM插件端的方向，不套用AC701球号、叠层、速率或SI资格。详见[本次源/PCB方向复核](../04_PCB/global_relayout_20261112/stage14_3313_90deg_trial/vref_four_group_native_20261115/PCIE_endpoint_direction_review_20261116.json)。

# XC7Z015 开发板原理图设计合同（S0）

## 2026-10-20 当前合同与检查点

本版为**室温实验板**，用户接受J6的0～70°C器件额定范围；不等于整板全温验证。

当前原理图16页、587器件、2825逻辑引脚、526网络；2660已连接、165显式NC，无空网未标NC或已接网NC。第三轮数字POR、通用主机冷启动实现合同和整板电源/Host控制整改已落图。最终保存重开严格DRC为空，POR248项与电源159项检查通过；与修复前电气基线逐器件身份/型号和逐针网络差异为0。第16页已通过正常元件/导线接口重建，保留器件UniqueID；原生页UUID f8ce02668c718371。

数字POR分配47.2ms、电源前段30.9ms，完整冷启动分配119.08ms（含2ms guard，余0.92ms）。该有限合同含明确负载、吞吐、startup及样板准入条件；不是实板全PVT保证。实际早期PL镜像592636B，cap600KiB，完整MAC/HDMI/96GPIO应用在cap内尚未证明，阶段2不得全PL重载破坏枚举。通用主机冷启动自动枚举要求保持。

审核材料：03_Schematic/exports/agent_review_20261020_review3/ROUND3_REVIEW.md及verification_20261020_review3.zip。用户已手动更新PCB，最新587器件/2004线/718过孔+4独立焊盘；其PCB连接及布线完成状态须另行验证。包提交后按用户授权继续PCB实施，原理图有限项目通过不代替最终PCB/实板验收。下方历史计数与旧等待要求已被本节覆盖。

2026-10-17 最新续作覆盖下方旧 DRC 汇总：P6 U34 的 `SD_CARD_3V3` 支路已增加真实系统库 `Netport-BI` 并清除输出线显式重复网络名；P1–P9 逐页严格 verbose API `eda.sch_Drc.check(true,false,true)` 均返回 `[]`，P6 `sch_run_drc({strict:true})` 返回 `passed=true`，检查后恢复 P6，页面保存返回 `true`。修改后 Protel2 与 `pin_to_net.csv` 对比为2000活动pin映射完全一致，缺失/错网/多余/重复均为0；CSV 保持原文件与 SHA，因为内容无需改写。原生 DRC TXT 尚未重新导出，九页视觉近景 QA 仍继续。U34 六脚均未标 NC，QOD/VOUT 按 TI 数据手册允许方式短接。详情见 `02_Components/verification_report_20261014.md` 第138–140节。G0 机械估算不作为原理图阶段阻拦门槛。

2026-10-17 九页器件间距扫描：360个真实器件符号的BBox两两相交为0；P2 `02_chip_bank502_ddr` 有52对间距小于10单位，集中于C110–C141 DDR VDDQ/GND去耦阵列，最小约1单位；P5 `05_power_tree` 有C8/R74一对约5单位。未自动移动器件，避免破坏其连接导线；上述间距项需结合可读缩放图像判断后再决定是否重排。详情见验证报告第141节。

2026-10-17 FTDI 12MHz 晶体负载修正：X6=`ABM10AIG-12.000MHZ-4Z-T3`（Abracon，CL=10pF，工作温度−40…+125°C）；C47/C48 已从原27pF真实库件替换为系统库 LCSC `C513722/CC0100JRNPO6BN150`（15pF±5%、C0G/NP0、C01005），器件字段未手改。FTDI AN_558 说明27pF仅为示例，应按晶体制造商负载选值。`CL≈C1·C2/(C1+C2)+Cstray`，本值对应约2.5pF的目标总寄生；该寄生和实际振荡起振裕量仍需PCB阶段根据布局核验。用户确认板级环境范围−20…+40°C。全页 `pin_to_net.csv` 有2141条记录（2000活动、141 NC；活动空网、NC误接、重复pin均为0），SHA-256=`A61E3123092123E3D7B92A83F3DA685FB3DEB6AE68BC521D1A4E68E94F68C878`；本轮修改后Protel2活动pin映射与该CSV逐项完全相等，因此保留文件不重写。P5/P6已保存并归档；此前的 `passed=false` 均属U34修复前历史状态。当前 P1–P9 SDK 严格 verbose 检查均为空数组；原生TXT仍未取得。

2026-10-17 U5固定3.3V Buck滤波闭合：现用TI推荐稳定滤波组合 `L1=2.2uH`（LCSC C696488、MPIT6045-2R2M-LF，4.6A）与 `C3=22uF`（LCSC C45783、CL21A226MAQNNNE）；旧4.7uH/10uF组合不在TPS62162推荐LC组合表内。U5为固定输出、内部补偿版本，FB pin5接GND、VOS pin6接输出；无需外部补偿器件。实际有效电容、瞬态和PCB布置仍需板级复核，详见验证报告第130节。

2026-10-17 U6 DDR Buck 补偿修正：TI TPS54320 Figure 31 显示 Type2A 高频电容应跨 COMP 与 GND；原 C16 pin2 错接在 R8/C15 中间节点。现 C16 换为真实系统库 LCSC `C307512/CL10C821JB8NNNC`（820pF、C0G、C0603）并接 COMP→GND；R8/C15 保留串联支路，C17 保持跨 R5。P5 与九页严格 DRC 全通过，环路一阶值及实测边界见验证报告第131节。

状态：原理图仍处于结构复核与九页美化阶段，未宣布完成；不重跑 Vivado，G0 机械不作为原理图门槛。PCIe GTP REFCLK 的 C144/C145 与 P5 U33/R124–R126/C146/C147 的 AVTT 联锁均已入图；U13/U17 使用真实立创库 WSON-6-EP 器件，NC 与 EP/GND 按网表核验。现有全页统计为360个 part 符号实例/357个唯一位号、2141条 pin 记录（2000活动、141显式NC；活动空网、NC误接、重复pin均为0）、446个Protel2网络块；本轮实时 Protel2 与CSV活动 pin→net 逐项完全相等。2026-10-17已补齐PS MIO[8:2]七个20kΩ boot straps，并在P6通过真实库U34/C149–C151建立SD卡侧3.3V受控上电、移除R80旁路；P5 USB2_D_P/VBUS网表分离已复核并保存。P1–P9当前 SDK 严格 verbose DRC 均返回空数组；原生 TXT 与九页视觉近景 QA 仍待补齐，因此尚未宣布 PCB 阶段或原理图完成。用户确认环境范围−20…+40°C；按TI DRV/WSON-6 JEDEC θJA=100.2°C/W，U13高线估算Tj≈112°C、U17四路保守电流估算Tj≈111°C，均为首阶筛查；PCB实际θJA、XPE代理电流/静态启动负载和突发断电边界仍待核查。

> **2026-10-14 历史 checkpoint（不代表当前状态）**：Bridge 当前仅连接唯一 EDA 窗口 `6e4f6b9f-d489-47b3-915d-5e3d9a6c64e3`，`status=ok` 且挂起请求为 `0`；保存并重载后九页严格 DRC 均为 0 条目，原生 DRC 导出 `C:/Users/Henry/Downloads/schDrcLog_2026-10-14_verified.txt` 与保存后逐页复核记录 `C:/Users/Henry/Downloads/schDrcLog_2026-10-14_post_reopen.txt` 均为 0 fatal / 0 error / 0 warning / 0 info。`POWER_EN` 已由真实 `R71=C17168` 通过 `VBUS_5V→R71→POWER_EN` 默认拉高，`PS_POR_B` 已由真实 `U23=C9900000854` 监控器接入 U1，`U23.MR#/VDD` 已并入官方网表实际电源网 `PWR_3V3_FB`，`R36.1` 已改为实际 `PWR_1V8`，未消费的 `X2` 已从工程删除。历史证据见 `02_Components/verification_report_20261014.md`；当时备份为 `90_Archive/goal_loop_20261013/post_vcco_mio0_net_merge_20261014.eprj2.backup`，SHA-256 `5343CB2C60F2676037F5FCAE35E7A09BAD15CCF045438CEF74DACE04BCE819B`。

> **2026-10-16 J7 PCIe 历史检查点（方向文字已勘误）**：当时记录误把 `A16/A17/A21/A22` 写成 FPGA RX、`B14/B15/B19/B20` 写成 FPGA TX_AC；此Endpoint视角文字由上方2026-11-16原厂表复核撤销，不能用于施工。当前正确源/PCB方向为A侧TX_AC、B侧RX，C82–C85只串TX，J7为64脚/25显式NC。历史记录中的`A01/B31=PCIE_PRSNT_N`、REFCLK/PERST及+12V和P8检查结果仅对应当时版本。历史文件保留：`90_Archive/goal_loop_20261016/post_J7_lane_direction_remap_20261016_0041.eprj2`，SHA-256 `B837216DE328870353791C7C3D971CF5B02763DB41313A9D6700717E39D1E321`。

> 历史快照（2026-10-13）：D6/D7 以真实 LCSC 对象加入 P7、R16/R17 版面整理、P4 接口清理、P1/P4/P6 空 wire.net 修复并保存后，当时的全板实时结构审计为 `86` 个 part 实例、`83` 个唯一器件、`1424` 个管脚、`103` 个 NC、`1321` 个活动管脚；当时 DRC API 聚合返回 `97 warning`。该快照不代表当前状态。

日期：2026-10-12

## 2026-10-13 用户事实修订与工具更新

- 用户确认硬件验证已完成；本项目不再把“安装 Vivado 2023.1”作为当前原理图完成条件，也不再用 Vivado 版本缺失解释当前工作阻塞。已有硬件验证证据按用户确认纳入当前基线，工具版本差异只保留为历史说明。
- 机械资料已从 `referrence_materials/ALINX_AX7015B_2023.1/Hardware/03_structure size/` 找到并渲染复核；本项目初版机械候选记录见 `02_Components/G0_mechanical_candidate_20261013.md`。候选板框为 `100 × 98 mm`、四角安装孔，状态为 `Provisional`，不伪称为最终 PCB 制造数据。
- EasyEDA Pro 已由 `3.2.186` 更新到 `3.2.206`；升级安装包和 SHA-256 记录在 `90_Archive/tool_installers/`。升级后工程重新打开，Bridge 健康、EDA 版本回读 `3.2.206`，官方 DRC 仍为 `97 warning` 聚合结果。

本文件是当前原理图设计的唯一入口。未在本文件或后续 Decision Record 中确认的内容，不得直接写入 EasyEDA 工程。

## 2026-10-13 接口端问题纠偏与结案记录

用户提供的当前画布截图发现了前一轮几何审计没有覆盖的接口语义问题。以下保留问题发现过程；本轮已经完成可由当前工程和 API 证据确认的修复：

- P1/P2 的 DDR 区域同时存在“短 Wire + 蓝色网络名称”的标签式接口和红色 `NetPort`。其中没有真实器件或真实网口锚点的对象已逐个删除；保留的 DDR 接口均已回读到真实 U1/U2/U3 管脚或合法跨页端口。
- P4 原有红色 PCIe/SFP/控制接口中的 23 个 port-only 悬空短线/网口已删除；P4 当前保留的 20 个 NetPort 均连接到本页真实器件/去耦/时钟管脚。P8 的 J7/J8/J9 仍提供 PCIe/SFP 的真实跨页对端。
- P6 截图中的独立 `GND` 短线/网口没有落到器件 pin 或真实 GND 分支，已删除。

- P6 该截图对应对象已逐个核对并删除：Wire `bc119962031b4e2f`（`[1225,370]→[1160,370]`）和 GND NetPort `7627521bff7c4866`；删除前没有邻近真实器件 pin，删除后两对象均回读不存在。

- P1 清理结果：删除 76 条只有 `DDR_*` 名称、另一端没有真实器件 pin/NetPort 锚点的 Wire 及其 76 个网口；另删除 2 个同样无锚点的电源网口。保存回读后 P1 为 `unconnectedPins=0、unanchoredPorts=0、portOnlyLines=0、freeWireObjects=0`。
- P2 清理结果：删除 78 条只有 `DDR_*` 名称且两端均无真实器件 pin 的 Wire 及其网口，另删除 `U2_DDR_ZQ/U3_DDR_ZQ` 两条确认孤立的 Wire/NetPort。保存回读后 P2 为 `unconnectedPins=0、unanchoredPorts=0、portOnlyLines=0、freeWireObjects=0`。
- P4/P6 复核结果：P4 原有 23 个 port-only 悬空短线/网口已删除，其中 20 个为重复的 PCIe/SFP/控制接口，3 个为重复的 GTP 电源端；P4 本地 3 条 GTP 去耦连接已恢复并显式写入网络。P4/P6 当前均为 `unconnectedPins=0、unanchoredPorts=0、portOnlyLines=0、freeWireObjects=0`。
- 当前可恢复检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_p1_interface_orphan_cleanup_20261013.eprj2.backup`、`xc7z015_devboard_schematic_after_p2_interface_orphan_cleanup_20261013.eprj2.backup`。

因此，原有 `pin_to_net` 和 `anchorless` 统计不能单独证明接口语义闭合；本轮已用逐对象几何回读补足该证据。当前全页确认没有活动管脚悬空、无锚点 Wire 或无锚点 NetPort，但严格 DRC 仍有合法的单端/跨页接口 warning，不能宣称 DRC/ERC 零告警。

## 1. 设计目标

- 主器件：`XC7Z015-2CLG485I`，0.8 mm BGA。
- DDR：两颗 `MT41K128M16JT`，组成 32-bit DDR3L，目标容量 512 MB，电压 1.35 V。
- 启动与存储：原生 MicroSD 启动，QSPI 启动/配置；不复制 ALINX 旧方案中的 eMMC 和 1.5 V DDR3 电源方案。
- 外部接口：PCIe x4 机械位、目标 x2 电气链路；双 SFP；1 GbE RJ45；HDMI 输出；USB 2.0；USB-C 5 V；JTAG；两组 1.27 mm、2×30 GPIO。
- 机械目标：目标板尺寸不超过 100 mm × 100 mm、初步目标 6 层；板框、连接器和安装孔资料供后续 PCB 阶段使用，不阻止当前原理图电气复核或美化。

## 2. 证据等级

每个设计结论必须标记为以下之一：

- `Frozen`：已有项目计划、官方/厂商资料或已选真实器件证据，允许进入当前原理图。
- `Provisional`：用于页面规划或资源占位，不能据此完成器件选型、PCB 封装或电气承诺。
- `Blocked`：缺少关键证据，必须停止该分支，不能用“改属性”绕过。

原理图阶段的 `Blocked` 仅用于尚未解决的电气结构、器件引脚角色、供电、功能路径或 NC 语义缺口。G0 板框/高度/key-notch、层叠与阻抗、入口保护的实际 PCB 回流/摆放和实板波形/温升属于 PCB/实测输入，不作为原理图或美化阶段的阻拦门槛。F1 当前已确认是 `C669443 / 1206FT 5A` 一次性保险，串联路径和后级限流已复核；USB-C Sink Rd 由 TUSB320 内部实现；SiI9134 AVCC18、PVCC1/PVCC2 与 AVCC33 的滤波供电已补齐。仍未完成的数据手册计算或器件级功能核验应在当前阶段继续闭环，不能用属性编辑绕过。

## 3. 原理图页面分工

每一页只负责一个清晰的功能域。跨页连接使用明确的网络标签/端口，不使用跨越多个模块的长线。

| 页码 | 页面 | 内容边界 |
| --- | --- | --- |
| 01 | `Chip_Bank500_501` | XC7Z015、PS Bank 500/501、JTAG、复位、启动相关 MIO、PS 低速接口 |
| 02 | `Chip_Bank502_DDR` | Bank 502、两颗 DDR3L、地址/命令/数据、VREF、VTT、终端和时钟 |
| 03 | `Chip_PL_IO` | PL Bank13/34/35、GPIO 排针、LED、普通控制与状态信号 |
| 04 | `Chip_GTP` | GTP 电源、参考时钟、PCIe x2 和双 SFP；硬件资源验证已由用户确认完成，原理图阶段不再以 Vivado 为冻结门槛 |
| 05 | `Power_Tree` | USB-C 输入、保护、各路电源、上电时序、PG/EN、去耦和测试点 |
| 06 | `Boot_Storage_Debug` | QSPI、MicroSD、JTAG、UART、启动模式和电平转换 |
| 07 | `Ethernet_USB` | RGMII、PHY、RJ45 磁性器件、USB ULPI/USB2.0、晶振和复位 |
| 08 | `PCIe_SFP` | PCIe 连接器、双 SFP、差分对、管理信号和连接器侧电源 |
| 09 | `HDMI_XADC_GPIO` | HDMI 输出、XADC、剩余 GPIO、指示灯和调试测试点 |

## 4. 器件建立规则

1. 所有可采购器件必须先从立创商城/真实 EasyEDA 库对象选择，并记录：LCSC `C` 编号、制造商料号、库对象/器件 UUID、封装、数据手册和选择日期。
2. 不允许通过直接编辑 `name`、`prefix`、`manufacturer`、`package` 或其他属性，把一个器件伪装成另一个器件。
3. 不允许把通用占位符当作最终器件继续向后推进。没有真实库对象时，只能保持 `Blocked`，或使用明确标注的临时框图，不得混入最终原理图。
4. 每个关键器件都要有“符号 pin → 实际引脚号 → 网络 → 封装焊盘”的对照记录；BGA、DDR、连接器和电源芯片必须优先完成对照。
5. 原理图中的 NC 只能用于数据手册明确未使用的引脚；“暂时不知道怎么接”不是 NC。

## 5. 页面布局规则

- 先确定页面和功能块，再放真实库器件；不得把所有器件堆在同一页。
- 统一网格；器件、引脚端点、线和标签必须落在同一有效网格上。
- 默认信号方向为左到右，电源从上到下；输入、输出、时钟、复位和电源分区明确。
- 每个功能块保留可读的空白间隔；器件、文字、网络标签不得互相遮挡。
- EasyEDA 多部件器件必须连续放置并保持同一位号；不跨页复制子部件。当前 U1.1-U1.4 因此集中在 page 01 的 A2 版面内，后续跨页信号通过网络标签/端口连接。
- 使用短、正交、可追踪的线；连接器和跨页信号用分组标签；差分信号统一 `_P/_N` 命名。
- 网络命名只表达一个电气含义，避免同一信号出现多个拼写；低有效信号统一使用 `_N` 或项目确定的单一约定。
- 去耦电容靠近对应电源引脚；DDR、GTP、PHY 和 HDMI 的高速/敏感部分保持独立功能块。
- 每页完成后才进入下一页，并保留一次可恢复的检查点；不生成无意义的副本文件。

## 6. 阶段边界（旧 G0/G1 标签不作为当前原理图门槛）

### 后续 PCB 的机械输入

- 记录目标板框、孔位、PCIe key/notch、连接器高度/方向与板边净空；这些决定 PCB 机械可制造性，不阻止继续完成原理图结构闭环和版式整理。

### 当前原理图电气闭环

- 逐器件核对实际库符号、引脚、网络/NC、电源域、时钟、复位、启动、DDR、外设和连接器方向；用户已确认的硬件资源验证作为输入，不要求为此安装或运行 Vivado。
- 任何发现均按“发现→最小修复→实时回读→严格 DRC”循环处理；电气回归后继续进行原理图美化。

原理图阶段的验收依据是功能与电气连接、器件来源、逐脚网络/NC、严格 DRC 和可读性闭环；G0 机械细节只在开始 PCB 机械布局前解决。

## 7. 参考资料使用边界

- `ALINX_AX7015B_2023.1` 和 `XC7Z015 AC7015B`：用于页面组织、Zynq/DDR/启动/调试/接口拓扑参考。
- ALINX 旧方案的 eMMC、DDR3 1.5 V、电源时序和具体器件值：仅作历史参考，不得直接复制到本项目。
- `aijuboard_comp9pcb`：先参考其中的勘误，不把其未经复核的 T1、D6–D8、T3–T6 等连接当作事实。
- 其他 Zynq/Altium 项目：只用于比较模块边界和常见接口实现，不替代本项目的官方 pinout、数据手册和真实 LCSC 器件证据。

## 8. 当前决策

- 当前唯一的工程整理入口是 `WORKSPACE_MAP.md`；当前设计入口是本文件。
- 旧的 `06_EDA\XC7Z015.eprj2` 保留为已备份的旧工作区，不作为新设计的事实来源；该文件仍被其他进程占用时不做移动、覆盖或修复。
- 当前有效 EasyEDA 原理图工程位于 `03_Schematic`；G0 机械候选资料单独保留给后续 PCB 阶段。
- GitHub 参考以“原理图规则可验证、项目有真实使用信号、与 EasyEDA 实际格式相符”为筛选条件；PCB 布线自动化不纳入本轮方法。

## 当前验收快照

- **2026-10-16 实时基线，覆盖下方旧日期统计**：Bridge 当前连接一个 EasyEDA 窗口，工程 UUID `d2795c619dd6aaf1641ef017bf05f0ca0dcd54750091ff0f9a8a75146c70dc45`。九页上次全页严格 DRC 均通过；本轮 J6 改动后 P7 再次严格 DRC 通过，零错误/警告/信息。当前 `02_Components/pin_to_net.csv` 共 `1925` 条管脚记录：`1795` 个活动网络、`130` 个显式 NC、活动空网 `0`、NC 误接 `0`、缺失映射 `0`、重复记录 `0`；P7 实时 API 审计为 `208/208` 管脚、`192` 活动、`16` NC、空网/多网 `0`。CSV SHA-256：`78DC3CC51079F6836FAE4B4FE4B2010BCB77E40F30BD6ED2A3435DADEEFA26E9`。本轮原生 DRC TXT `C:/Users/Henry/Downloads/schDrcLog_2026-10-16_P7_ETH_SHIELD_zero.txt` 仅含开始/完成两行，0 fatal/error/warning/info。已保存恢复点：`90_Archive/goal_loop_20261016/XC7Z015_RevB_post_J6_ETH_SHIELD_20261016.eprj2`，长度 `12,595,200`、SHA-256 `8C0D883C4A885E25EE4AD8C3132D4EAA83B6C61B4CDEFA53CB7F3137C30970E2`。此数据门不替代高速 PCB 布局、物理电源波形、屏蔽外壳连接决策或视觉版式复核。
- （历史快照）`02_Components/pin_to_net.csv` 曾为 1424 条；2026-10-14 快照为 `1741` 条，`1602` 活动、`139` 显式 NC、活动空网 `0`；唯一实际位号 `188`。这些数字不代表当前状态。
- GND 专项回读：当前逐脚几何/网络图复核中，所有识别出的 GND/AGND/DGND/PGND 活动管脚均命中合法 GND 类网络，缺失 `0`。新增 P4 连接为 `X4.3→GND`、`R21.1→PWR_3V3_FB`、`R21.2→SFP_REFCLK_OE→X4.1`、`C24.2→GND`；不能把 R21.1 误记为 GND。P7 的 X3.4 已在原生画布补画并保存实体 Wire 后复核。
- 独立几何复核进一步对逐页 `GND/AGND/DGND/PGND` 管脚与真实 `Netport-BI/GND` 连通分量做图遍历：新增 D6/D7 后 API 识别到 `128` 个活动 GND 类管脚；原有图遍历缺口为 `0`，新增 D6.3/D6.8/D7.3/D7.8 均逐脚命中实体 `GND` Wire 和真实 GND 网口；不把“有 GND 名称”误当成真实 GND 连接。
- 官方 `sch_Drc.check(strict=true)`：2026-10-14 当前实时结果为 `0 fatal / 0 error / 0 warning / 0 info`，原生导出见 `C:/Users/Henry/Downloads/schDrcLog_2026-10-14_verified.txt`；旧的 `97 warning` 仅为历史快照，不能再作为当前状态。
- 历史单次 DRC API 的 `105`、原生导出 `198`、D6/D7 加入前的 `57` 和后续 `97 warning` 均保留为历史证据，不能与当前零告警结果混用；此前 `$7Nundefined` 已确认是运行态缓存残留，不是落盘源码中的真实导线。
- `SD_CARD_DETECT_N` 历史处理与当前功能边界：2026-10-13 曾为消除与相邻 GND 图形重叠而移动端口；2026-10-15/16 实时制造网表确认 J3 的 `CARD DETECTION` 脚为显式 NC 且无 SoC 消费端，当前卡检测功能未实现。DAT0..3、CMD、CLK、VDD 和地脚仍通过 U26 完整接入；不得把旧端口记录当作当前卡检测已闭合证据。
- 2026-10-13 根据 `schDrcLog_2026-10-12.txt` 与原理图图像/几何读回，已删除第 4 页唯一真实孤立网络 `PCIE_CLKREQ_N`（线 `[940,490]→[900,490]` 及其孤立网口）；删除后官方 DRC 聚合 warning 从 `160` 降为 `159`，当前日志文件中的 `160` 是修改前快照。
- 同步清理了 33 个同页、同网名、同坐标的重复 netport；清理后重复网口组=0，未改变保留网口、器件 pin 或跨页网络。
- 页面 1 的 U1.2/U1.4 线缆重叠已拆开并重新读回，U1.4 的 VCCO_MIO0/MIO1 未再与 HDMI/GPIO 信号形成多网连接。
- 图像/几何复核：真实器件活动 pin 未匹配到线端点的器件数为 `0`，当前无端点孤立导线数为 `0`；页面 1、2、5、7、8 的红色菱形为跨页网口，不应按“悬浮器件”处理。2026-10-14 当前 P4 只保留实际使用的 `X4/R4/R21/C18–C20/C24`，旧的 X2 记录已删除并只保留在历史文档中。
- 页面边界复核：P2、P5、P6、P7、P9 已调整为 A2 实际画布 `23.38 × 16.52 inch`，P3、P4、P8 保持 A4，所有器件/管脚/导线/网口均在对应页面边界内；P1 已为同尺寸画布。
- 空 `wire.net` 专项复核（2026-10-13 续）：P1 的 19 条、P4 的 3 条、P6 的 2 条 pin↔NetPort 导线已逐条补写同名网络；九页当前空 `wire.net=0`，不再把“可由几何推导”留作落盘歧义。
- 2026-10-13 孤立导线清理：前轮全页逐折线顶点审计删除了 `7` 个确实没有任何真实器件 pin/Netport 锚点的残留 Wire primitive；本轮又按用户截图定点删除 P6 的 Wire `bc119962031b4e2f` 与 GND NetPort `7627521bff7c4866`，完成 P1/P2 的 DDR 端口孤立项清理，并完成 P4 的 23 个 port-only 接口清理。删除/恢复后九页接口审计为 `unanchoredNetPort=0、unanchoredNetFlag=0、portOnly=0、danglingWire=0`。
- P7 X3 GND 端点修复：逐几何分量复核发现 X3.2/X3.4 原 Wire 虽有 `GND` 名称但未连接到同一分量内的真实 GND 菱形；已在 `(1070,1070)`、`(935,1070)` 创建两个真实 `Netport-BI/GND`，保存后 `GND pinOnly=0`。
- P7 跨网残留修复：几何审计发现一条历史折线实际同时触及 `VCCO_MIO1_1V8`、R1/R2 与 `GND`，另一条同时触及 `USB_XO`、X3/C22 与 `USB_HOST_VBUS`；已用官方 Wire 删除/创建 API 拆分为独立的 `VCCO_MIO1_1V8`、`PS_MIO_VREF_0V9`、`GND`、`USB_PHY_RESET_N`、`USB_REFCLK`、`USB_XO` 和 `USB_HOST_VBUS` 导线，并绕开 X3.2/X3.4。历史九页几何复核为 `1404` 管脚、活动悬空 `0`；本轮新增 D6/D7 的 `1424` 总管脚、`1321` 活动管脚、`103` NC 管脚均已写入 pin-to-net，新增脚增量核验无活动空网、无 NC 误接。
- 跨页接口语义复核（最新 Wire 连通分量口径）：`254` 个单器件 pin 的有名导线分量均能在同页找到同名真实 `Netport-BI`；最新九页实时回读得到 `41` 条跨页端点线，全部在其他页面找到“物理 pin + 同名 Netport”，`unmatchedPortOnly=0`。此前记录的 `177` 是旧的单 Netport 分量统计，包含折线拆分/共享节点重复计数，不是当前悬空接口数量。为保持版面可读性，不向每个同名电源/DDR 管脚重复追加菱形网口。
- 2026-10-13 续的官方 Wire 顶点容差审计进一步确认九页 `pinNoAnchor=0`、`NC wired=0`、`portNoAnchor=0`、`wireNoAnchor=0`，全板 `port-only network=0`；P3 D5 的一次未命中仅是浮点坐标字符串比较假阳性，P7 的一次 28 端口读数是切页瞬态，稳定回读后均为 `0`。
- G0 仍为 `Provisional`：已形成 `100 × 98 mm` 初版板框、四孔候选和真实 J7/J8/J9 封装清单，但连接器高度/方向、PCIe key/notch、板边禁布和 3D/courtyard 碰撞尚未由 PCB 封装与机械图冻结。硬件验证按用户确认完成，不再把 Vivado 2023.1 作为当前阻塞。
- USB 接口决策已落地：J5 `C9900012665` 作为 USB-C 5 V/CC 电源入口，DP1/DP2、DN1/DN2、SBU1/SBU2 全部为显式 NC；P7 新增真实 USB-A Host `J13=C157903`，其 D+/D− 接 `USB2_D_P/N`。真实高侧开关 `U14=C24593` 由 `U9.CPEN→USB_VBUS_EN` 控制，`U14.IN→VBUS_5V`、`U14.OUT→USB_HOST_VBUS`，`J13.VCC→USB_HOST_VBUS`；`R20=C25804`（`0603WAF1002T5E`，10 kΩ）串接 `USB_HOST_VBUS↔USB_PHY_VBUS`。该拓扑与 USB3320 Host 参考要求一致，仍需在 PCB/电源阶段核对电流、热和保护布局。
- 重新连接后已通过官方 API 执行 `eda.sch_Document.save()`；当前主工程仍为 `03_Schematic/xc7z015_devboard_schematic.eprj2`，没有切换到旧 `06_EDA` 工程，也没有修改器件身份字段。
- P4 新增真实 `R4=C881316` 的 100 Ω GTP 参考电阻、`C18–C20=C14663` 三路模拟电源去耦、`X4=C2014921` 125 MHz LVDS 振荡器、`R21=C23162` 4.7 kΩ OE 上拉和 `C24=C14663` 100 nF 去耦；P5 已使用真实 LCSC 库对象补齐电源外围：`C1–C14`、`L1–L2`、`R5–R13`、`C15–C17`、`C23=C14663`、`U12=C7519`、`D1=C78395`、`F1=C669433`；P2 新增真实 `R14/R15=C25094` DDR3L ZQ 校准端接；P3 新增真实 `R19=C144640` 与 `D5=C125099` 的 `FPGA_DONE→698 Ω→LED→GND` 状态块；P9 新增真实 TI `D2–D4=C1973193` HDMI 入口 ESD 阵列并为库 NC 脚加显式 NC；P9 五条空 `net` 线已按真实接口语义修复；P7 新增真实 `X3=C9900010233` 24 MHz 晶体与 `C21/C22=C509264` 18 pF 负载电容并恢复 U9.25/U9.26 的真实管脚端点连接；P7 追加真实 USB-A Host `J13=C157903`、VBUS 开关 `U14=C24593` 和 `R20=C25804`；X3.2/X3.4 的 GND 分支已补到真实 GND 菱形网口。另按 TI TPS6216x 数据手册修正真实 `U5=TPS62162DSGR` 的固定输出连接：`U5.5/FB→GND`、`U5.6/VOS→PWR_3V3_FB`；按 TI TPS51200 数据手册补齐 `U7.6/REFOUT→C23.1/DDR_VTT_REF`、`C23.2→GND`。全板逐脚回读为 `1404/95/1309/0`（总数/NC/活动/活动悬浮）。
- P4 新增真实 `R4=C881316` 的 100 Ω GTP 参考电阻、`C18–C20=C14663` 三路模拟电源去耦、`X4=C2014921` 125 MHz LVDS 振荡器、`R21=C23162` 4.7 kΩ OE 上拉和 `C24=C14663` 100 nF 去耦；P4 后续逐脚复核发现 `X4.1/OE` 与 `R21.2` 未落在线段上，已用官方 Wire/Netport API 补成 `R21.1→PWR_3V3_FB`、`R21.2→SFP_REFCLK_OE→X4.1`，并保存为真实 `Netport-BI`。其余 P5/P2/P3/P9/P7 的真实库器件与连接保持不变；全板逐脚回读为 `1404/95/1309/0`（总数/NC/活动/活动悬浮）。
- 最新可恢复检查点：P4 真实 GTP 振荡器添加前源文件备份 SHA-256 `EF34DACCCD6A320237C9F94A961D269648A93689687B4860E1DA72EE279EB792`；P7 原生 X3.4 GND Wire 保存并切页复核后的源文件备份 SHA-256 `241EF02B776A947989E98773E61B49CA3E3B3ACAFF98A3C27B53A33CC69A07C4`；P3 LED 版面整理后的源文件备份 SHA-256 `255746A398A58D1B6AEB54BFE56A728D68853422130CBFB8F9D6DF1ACA087B3F`，对应当前 1404 条 `pin_to_net.csv` SHA-256 `7AFD907DE2C68036661359C3BAA86D6F52FCAD260E6ABCDF79C877F1D2F6BDE1`。
- 本次孤立导线清理后的源文件备份：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_orphan_wire_cleanup_20261013.eprj2.backup`；SHA-256 `9DB1A47FE7E8B433D2E5E8596BB35F82D24F3E0943A174A31F44A42CDC0F011A`。对应当前 1404 条 `pin_to_net.csv` SHA-256 `7AFD907DE2C68036661359C3BAA86D6F52FCAD260E6ABCDF79C877F1D2F6BDE1`。
- P1 的 U1.T11=`RSVDVCC3`、U1.T14=`RSVDVCC2` 原先只有无网络名导线，现已各补一个真实 `Netport-BI` 并接入 `PWR_3V3_FB`；AMD UG865 对 `RSVDVCC[3:1]` 的要求为接 `VCCO_0`，没有修改 U1 属性或删除原导线。
- P5 已加入 USB-C `R9/R10` Rd、USB2 双路 ESD、VBUS TVS、`R11–R13` PG 上拉和 `USB_VBUS_RAW→F1→VBUS_5V` 串联路径；F1 的额定电压、保持/跳闸电流和温升仍需采购前用可读数据手册复核，不把真实库对象本身误当成参数签核。
- P5 的 `R8/C15/C16/C17` 已按实际库器件完成 TPS54320 COMP/反馈补偿网络；环路参数和最终稳定性仍保持 `Provisional`，不把原理图连接审计等同于电源环路签核。
- P1 已加入真实 LCSC `R16/R17=C854436` `RT0402FRE0780RL` 80 Ω ±1% DDR3L DCI 参考电阻；`PS_DDR_VRN_502→R16→DDR_VDDQ_1V35`、`PS_DDR_VRP_502→R17→GND` 已逐脚回读。所选真实 `MT41K128M16JT` 库器件的实际地址范围不使用 `PS_DDR_A14_502`，因此 U1.G19 已设置显式 NC；没有通过修改器件属性绕过该差异。
- P7 已加入真实 LCSC `R18=C365221` `HPCR0603F8K06K9` 8.06 kΩ ±1% RBIAS 电阻；`U9.24/RBIAS→USB_RBIAS→R18.1`、`R18.2→GND` 已逐脚回读，GND 端为真实 `Netport-BI/GND`。
- P7 已加入真实 LCSC `D6/D7=C1973193` `TPD4E02B04QDQARQ1` 以太网 MDI 分流 ESD 阵列；D6 接 `ETH_MDI0/1_[P/N]`，D7 接 `ETH_MDI2/3_[P/N]`，每颗两个 GND 脚接真实 `Netport-BI/GND`，每颗四个库 NC 脚保存为持久化 `NoConnected=true`。该器件选型将原“以太网入口保护器件”从 `Blocked` 推进到 `Provisional`，最终保护布局、回流和 PCB 参数仍未冻结。
- P7 的 R1.2、R2.1 原先只有器件管脚和空白位置，没有实际 Wire；已通过官方 Wire API 以真实 `PS_MIO_VREF_0V9` 连续网络接入该分压节点，保存后逐脚复核无活动悬空。
- 以太网 ESD 修改后的可恢复检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_ethernet_esd_20261013.eprj2.backup`；备份文件 SHA-256 `F73D2CB9812AB205D04C6B27168746257BDEF081E057EB2D6B879823F1F28306`，源文件因被 EDA 占用无法独立读取哈希，但备份与源文件字节数均为 `5107712`。

## 2026-10-18 P2 版式闭环追加

P2 的 U2/U3、R14/R15 与 C110–C141 DDR3L 去耦阵列原先位于既有两个下半页黑框之外；本轮仅新增黑色功能框并重排已有标题，未改器件、导线、网口、网络或 NC。新框实际 BBox 为 (559,119)–(2321,871)，覆盖组数据范围 (620,260)–(2230,805)；标题 DDR3L MEMORY / 32-BIT BBox 为 (1140,160)–(1309.67,176)。切页重载后仍存在；P2 verbose DRC []，随后 P1–P9 严格 DRC 全部 passed=true；Protel2 与 pin_to_net.csv 仍为 446 网络块、2000 活动映射，缺失/多余/重复均为 0。局部前后快照见 90_Archive/goal_loop_20261017/P2_DDR_memory_frame_reflow_20261018/。详见验证报告第143节。
2026-10-18 黑框标题 BBox 复核：P2 的 DDR3L / PS DDR BANK 502 标题已移入下方框内，P8 的 PCIe x2 CANDIDATE / DUAL SFP 标题已移入主 PCIe/SFP 框内。九页实际黑框 BBox 与自由文本 BBox 审计均为 textOutsideFrame=0；九页严格 DRC 全部 passed=true；Protel2/CSV 活动 pin 映射仍为 2000/2000，缺失、错网、多余、重复均为0。P8 局部前后快照见 90_Archive/goal_loop_20261017/P8_sfp_title_reflow_20261017/，P2 对应快照见 P2_DDR_memory_frame_reflow_20261018/。详见验证报告第144节。
2026-10-18 P6 文本可读性闭环：发现 BOOT POWER / CONTROL 与 L4、两条 SW1 说明与 U4 的文字/器件 BBox 相交；已将标题移到 (1840,215)，两条说明移到 (930,810)/(930,840)。九页实际黑框内自由文本与器件 BBox 相交数为 0，textOutsideFrame=0；九页严格 DRC 全部 passed=true；Protel2/CSV 映射仍为 2000/2000，缺失、错网、多余、重复均为0。局部快照见 90_Archive/goal_loop_20261017/P6_boot_title_reflow_20261017/。详见验证报告第145节。
- 2026-10-17 PS 启动绑带闭环：按 AMD UG585 v1.15 为 MIO[8:2] 七脚各加入20kΩ上/下拉，默认 `BOOT_MODE[3:1]=110` MicroSD，SW1 pin1切换为`100` QSPI恢复；MIO8=1/MIO7=0对应Bank1=1.8V/Bank0=3.3V。所有电阻均用真实LCSC C25765，SW1为真实C698216；MIO4两支路已命名`BOOT_MIO4_SD/QSPI`。MIO7的R114现为20kΩ下拉，启动时保持RTL8211E复位，需由FSBL释放并遵守PHY的10ms/30ms复位时序。九页严格DRC、全页pin网表及1733/1733个NetPort/NetFlag线锚点审计均通过；电气状态与归档信息见验证报告第135节。

### 2026-10-17 USB3320 Host VBUS 当前器件记录更正

- 活动工程制造网表中的 `R20` 为 `0603WAF1002T5E / C25804`、10 kΩ ±1%、100 mW，不是早期登记的 `C118155 / 1 kΩ`；它串联于 `USB_HOST_VBUS` 与 `USB_PHY_VBUS` 之间，作为 USB3320 RVBUS，不是下拉电阻。`02_Components/COMPONENT_SELECTION_REGISTER.md` 的当前器件登记已同步修正。
- C81=`C48970521`、120 µF，连接 `USB_HOST_VBUS→GND`，位于 USB-A/开关侧；与 Microchip USB3320 Host CVBUS 参考要求相符。此当前读回覆盖本文件第 140/142 行的旧历史料号记录；不因旧值在原理图中增删器件。
- 实时 Protel2 网表还确认 J5 的 DP1/DP2 接 `DBG_USB_D_P`、DN1/DN2 接 `DBG_USB_D_N`；两组数据线经 `U21=USBLC6-2SC6` 接到 `U20=FT2232HL` 的 DP/DM，U20 ADBUS0–3 接 JTAG_TCK/TDI/TDO/TMS，BDBUS0/1 接 UART。故本板 USB-C FTDI/JTAG 硬件已经存在，本文件第 140/142 行“USB2 data pins 显式 NC”的历史记录已过时；剩余的是 EEPROM/主机 MPSSE 驱动配置核实，不是再加一套下载器电路。
- TUSB320 `U29.PORT` 接地选择 UFP；`U29.VBUS_DET` 并非悬空，R115=`0402WGF9093TCE / C25799`、909 kΩ ±1% 从 `USB_VBUS_FUSED` 接至 `USB_VBUS_DET`，符合 TI 推荐 855–920 kΩ。2026-10-17 只重建 R115.2 到 U29.4 的局部正交导线路径，未加器件、未改变网络。
- R16/R17 版面整理后的最终当前检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_r16_r17_layout_20261013.eprj2.backup`；备份 SHA-256 `95DD97D426FF81385D7B23653B35CF78B9DFF14E318D8E252F31C8F6E03C3446`，源/备份均为 `5181440` bytes。当前 P1 BBox 重叠 `0`，R17 已从 `(940,440)` 移至 `(940,460)`，网络保持 `DDR_VRP/GND`。
- 最终当前结构审计（D6/D7 与 R16/R17 修改后）：P1–P9 共 `86` 个 part 实例、`1424` 个管脚、`103` 个 NC、`1321` 个活动脚；活动脚无导线 `0`、NC 误接 `0`、未锚定 NetPort `0`、无锚点 Wire `0`、不同网络名冲突 `0`、缺失 supplier `0`、真实器件 BBox 重叠 `0`。
- P4/P6 接口清理后的九页接口审计：`unanchoredNetPort=0`、`unanchoredNetFlag=0`、`portOnly=0`；P4 保留的 20 个 NetPort 均连接到本页真实去耦/时钟管脚，不是只有名称的空接口。
- （历史快照）官方 DRC API 曾返回 `97 warning`，严格结果 `false`；当前保存并重载后的官方严格 DRC 已为 `0 fatal / 0 error / 0 warning / 0 info`，证据见 `02_Components/verification_report_20261014.md` 和下载目录日志。
- （历史快照）2026-10-14 的 `pin_to_net.csv`：`1741` 条记录、`139` 个显式 NC；当前数字以上述 2026-10-16 实时基线为准。
- 接口端孤立项定位与修复：P7 坐标 `(930,1070)` 的孤立 GND 网旗、P4 的 23 个 port-only 短线/网口均已在建立检查点后清理；P1/P4/P6 的可推导空 wire.net 也已补写。当前图面若仍显示旧的灰点/旧接口，应先关闭旧页并重新打开当前源文件，不能把旧画布缓存当作当前工程状态。
- P7 孤立 GND 清理后的当前检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_p7_orphan_gnd_cleanup_20261013.eprj2.backup`；SHA-256 `F9B037AD35CFE648E8C435620086DBF53D4E91FCE5FC350CB1B510DB2093719B`。
- P4 OE 修复检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_p4_sfp_refclk_oe_fix_20261013.eprj2.backup`；SHA-256 `C80D292F75D55D9E7072A0DB8B7E66D91307A98102EA69DFF78B6AB3D368BDDF`。
- 简单导线网络元数据清理后的稳定检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_simple_wire_metadata_cleanup_verified_20261013.eprj2.backup`；SHA-256 `7039E3D3682D02FA2A5CE000018A49E0247F17E2CA76311D07A11F12A9128493`。复杂折线未再批量重建；一次失败试验已恢复到该稳定状态。
- P5 DDR_VDDQ_FB 与 P7 PS_MIO_VREF 修复后的最新可恢复检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_p7_ps_mio_vref_and_p5_fb_cleanup_20261013.eprj2.backup`；SHA-256 `42EFC125964F8EBAF67BEE5475AA695E04DBB5B61A577C8253E47B504644502E`。该检查点对应全页 1404/95/1309/0 管脚审计结果。
- DDR DCI 修复后检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_ps_ddr_dci_20261013.eprj2.backup`；SHA-256 `47D67F1F7C4476B9AD066F5004CD64C47AF39DC990B7584149527AD1AAF7BF0D`。
- 删除因 `PS_DDR_A14_502` NC 化而遗留的两个 `DDR_A14` 孤立跨页网口及导线后，复核 `netport-only=0`；检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_ps_ddr_dci_orphan_cleanup_20261013.eprj2.backup`；SHA-256 `7EDF00FA2B075574839409ECA6CFE5E58874C95D12C88032A6CA11704728A2AB`。
- USB3320 RBIAS 补偿后检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_usb_rbias_20261013.eprj2.backup`；SHA-256 `0B38D6CE9BCD802CD04430BB3DA49637740123C4C1962A379BA879B8F4C518FC`。
- GND 网口补齐后检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_gnd_netports_20261013.eprj2.backup`；SHA-256 `21FD6724E745B6956BB193DEEAD58F5D645731E7D1DE8826877F4208A6E11D64`。
- SD 检测误接 GND 网口修正后检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_sd_detect_gnd_cleanup_20261013.eprj2.backup`；SHA-256 `6BEDE046C3BD027B84723718B4B7CF50907E32987840940CB628D04FE7C19E91`。
- 版面 A2 调整后检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_sheet_a2_layout_20261013.eprj2.backup`；SHA-256 `839C0CD23ACA29FAB57E6075F59D5E957DE8F16E4BA6B1A8E9DF819609A3A364`。
- 补偿网络后检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_ddr_compensation_20261013.eprj2.backup`；SHA-256 `88CB0EAFDE97182697F97E22DF36B00235292D2842A077CF8F9A4F5EACEE38FA`。
- GTP 资源记录已补入 AMD PG054 对 `XC7Z015/CLG485` 的官方证据：4 路 GTP、`PCIE_X0Y0`；ALINX `pcie.xdc` 与官方推荐 GT 位置存在差异，故仍保持 `Provisional`，不伪称 Vivado 已通过。
- 2026-10-13 G1 约束一致性修正：验证用 `joint_board_candidate.xdc` 原先把 `pcie_perst_n` 错放到 `H6`，但真实原理图 `H6=HDMI_D7`、`PCIE_PERST_N=U1.G17/PS_MIO0_500`；现已修正球位并移除对 G17 的 PL `PACKAGE_PIN/IOSTANDARD` 约束，明确 `pcie_perst_n` 是 PS MIO0 例外，未改器件属性或原理图网络。当前 XDC SHA-256 为 `0D9CC791C64995CC9BE8AEE844EFCC9BB7C64E56249BBE4EA8CF8E7761F92D99`，移除前备份 SHA-256 为 `FEAF83444D26EF78D5B1E65C9AB35C23C2AB89554332893B7D772865C4BDC2B8`。最终 PS MIO/PCIe PERST# 时序仍保持 `Provisional`。
- 2026-10-13 GPIO 约束一致性修正：旧 `revB_gpio_bank34_35.xdc` 为未同步的 43 路候选映射，和当前 J11/J12 真实 GPIO 网络不一致；已将其移入带 SHA-256 的归档备份，并修正 `05_FPGA/hw_validation/revB_gpio_current_schematic.xdc`。当前文件只对 `GPIO_A_01..60`、`GPIO_B_01..59` 共 119 个 PL GPIO 按 U1 实际球位约束，CSV/XDC PL 子集精确匹配 `119/119`；`GPIO_B_60` 明确保留为 U1.A17/`PS_MIO13_500` 的 PS MIO 例外，不再错误放入 PL `PACKAGE_PIN` 循环。当前 XDC SHA-256 为 `7697C3AD10D2AAF8C27A774832DB1E03136D686BD3FB00FF19E0E95D66CC733F`；该 PS MIO 的 PS 配置、软件编号和连接器用途仍需 G1 最终确认。
- 变更后检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261012/xc7z015_devboard_schematic_after_pcIe_clkreq_orphanfix_20261013.eprj2.backup`；SHA-256 `D041C4AE57A4ADB04C949F94831BBE4EBEB62B94999DC3B20A5B2AAAB4315D3B`。
- 重复网口清理后检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261012/xc7z015_devboard_schematic_after_duplicate_netport_cleanup_20261013.eprj2.backup`；SHA-256 `858918F73FCD12AAEFE3215FE1140C6EB8CE4C12498A47276F87F633F0E939FE`。
- DDR ZQ 端接后检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_ddr_zq_20261013.eprj2.backup`；SHA-256 `FA53B5CEB9655474A20032DE8C06A0E3B2EE3048FD5F7576B2424DAC7353D837`。
- HDMI ESD 保护后检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_hdmi_esd_20261013.eprj2.backup`；SHA-256 `57539A447BA32E5207745974439E2A6561F9628557E9812225B5D2370B833C56`。
- USB 时钟真实管脚与几何整理后检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_usb_clock_cleanup_20261013.eprj2.backup`；SHA-256 `F16C784A23F88937F96EA31107AC148DE83711ED0F326DE636310129F8889C7C`。
- P6 SD 检测网口布局整理后检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_sd_netport_layout_20261013.eprj2.backup`；SHA-256 `6DC5CEDE6EC40B4EEF09E97FAA5C846F3F44DC340FF6E0CDB7EBD0E18E4C449B`。
- P7 跨网残留修复前检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_before_p7_crossnet_repair_20261013.eprj2.backup`；SHA-256 `D7F661510F13E7259C32D3ED259CE31BB746C3F9F9C86C7387A118C2E092363D`。
- P7 跨网残留拆分、U9.28 恢复后的检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_p7_crossnet_repair_20261013.eprj2.backup`；SHA-256 `6253CAB8D4427CEF259BFA7649934A080154AD2F0093B3A0A65474B3A57AB544`。
- EDA 运行态缓存清理前备份：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_before_p7_source_reload_20261013.eprj2.backup`；SHA-256 `7D89E21E2876A4964C6000A1D0928EC9A38C63975FEE05586CD3BE877BE6FC17`。重启并复核后的可恢复检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_p7_runtime_cache_restart_20261013.eprj2.backup`；SHA-256 `AEFB68B7B2EB9831EF50CDCEE969DF807048DCC1CC0CA1DE51BCF434CB0ED9C3`。
- 最新原生 DRC 归档：`90_Archive/workspace_reorg_20261012/drc_logs_20261013/schDrcLog_native_after_p7_runtime_cache_restart_20261013.txt`；SHA-256 `404AE174CDA578EC352C81D36883ECA00A889E904EBE03D42D7797E8775DEA3D`。
- 以太网 ESD 增量后的当前计数：`pin_to_net.csv` 为 `1424/103/1321/0`（总数/NC/活动/活动空网）；上文 `1404/95/1309/0` 为 D6/D7 加入前的历史检查点，不是当前总量。
- 以太网 ESD 修改后的可恢复检查点：`90_Archive/workspace_reorg_20261012/schematic_checkpoints_20261013/xc7z015_devboard_schematic_after_ethernet_esd_20261013.eprj2.backup`；备份文件 SHA-256 `F73D2CB9812AB205D04C6B27168746257BDEF081E057EB2D6B879823F1F28306`，源文件因被 EDA 占用无法独立读取哈希，但备份与源文件字节数均为 `5107712`。
2026-10-18 NetPort/NetFlag 锚点复核：逐页读取实体导线端点并按 1e-6 坐标容差匹配旋转后的 NetPort/NetFlag。P1–P9 所有网口与电源/地标记均命中实体导线端点，unanchoredPorts=0、unanchoredFlags=0；先前按状态中心坐标得到的候选项均为旋转图元浮点误差假阳性。详见验证报告第146节。
2026-10-18 原生 DRC TXT 导出：EasyEDA 3.2.206 原生 DRC 面板显示致命错误 0、错误 0、警告 0、信息 0；导出文件为 C:/Users/Henry/Downloads/schDrcLog_2026-10-18.txt，177 bytes，SHA-256 AFB71648C6BEA5930ED01E0A114C3F75DD080AC2773B2D6FE323405E739B2FA0。导出时活动页为 P6；其余八页已由 Bridge 严格 DRC 逐页复核通过。Computer Use 原生画面抽查 P2/P5/P6/P8/P9，未发现新的文字、端口或黑框重叠。详见验证报告第148节。
2026-10-18 可读性窄批次修复后恢复到安全检查点 `post_PCIe_REFCLK_AC_coupling_20261017.eprj2`，并重新施加 P1 QSPI/SD 12 个端口、P4 C20、P5 USB-C 四个端口和 P1 重复标题删除；当前 P1–P9 严格 DRC 全部通过。当前回退前状态归档于 `90_Archive/goal_loop_20261018/rollback_before_p2_wire_repair_20261018/`，详见验证报告第149节。
