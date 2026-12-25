# 真实器件选择登记表

本表只登记通过嘉立创EDA专业版“立创商城”检索并直接放置的器件。禁止通过编辑器件属性把其他器件改名为目标器件。

## 2026-10-19 供电/接口电平补齐后的最新器件清单

当前原理图与 PCB 均为 **476 器件**；以下替换均从真实商城 Device 创建，不是原器件改名。旧条目仅作历史，不得覆盖这些已同步的更正。

| 位号 | 当前真实器件 / 商城编号 | 实际用途与边界 |
|---|---|---|
| U5 / U18 | TPS62132RGTR / C81563；TPS62131RGTR / C2072603 | 主 3.3 V、1.8 V 固定输出 3 A 同步降压；C217/C218 为 10 nF SS；U6.EN 等待 1.8 V PGOOD |
| L1 / U16 / U19 | MPIT6045-1R0M-LF / C696487；MHCI04012-R47M-R8 / C329533；XFL4020-102MEC / C5355380 | 分别为主 3.3 V 的 1 µH、核心的 0.47 µH、1.8 V 的 1 µH 功率电感；**U16/U19 位号虽然为 U，实物为电感，必须 Top** |
| U11 | TLV75518PDRVR / C2868686 | HDMI 核心 1.8 V，输入改为主 3.3 V；C7=10 µF、C8=100 nF 都在输出，C257=1 µF 为新增输入旁路 |
| U23 | MIC811TUY-TR / C515516 | 3.08 V、至少 140 ms、推挽 PS POR；C249 为本地旁路。C90 是 U28 的输入电容，C91 是 U28 的 CT 定时电容，不能删作孤立件 |
| D4 | TPD4E05U06DQAR / C138714 | HDMI DDC/CEC/HPD 的 5.5 V ESD，实际有效 IO 为 1/2/4/5，GND 为 3/8，6/7/9/10 为 NC |
| U35 | TPS2553DBVR / C55266 | HDMI 5 V 限流与反向电压保护；R135=150 kΩ；输入来自 U36 输出，不再直接依赖 USB VBUS 最低电压 |
| U36 / L15 | TPS61099DRVR / C2842395；XFL4020-222MEC / C122469 | HDMI 专用可调升压，3.3 V→约 5.02 V；L15=2.2 µH，Top；C258/C259=22 µF 25 V 0805 / C45783 |
| R136 / R137 | RT0603BRD07402KL / C705774；RT0603BRD07100KL / C122538 | 升压 FB：402 kΩ/100 kΩ，均 ±0.1%。TPS610995 的实际输出为 3.6 V，不可误选为 HDMI 5 V |
| U37 | TXS0108EPWR / C17206 | SFP2 六条 PS MIO 管理线的 1.8↔3.3 V 转换；A 侧新网名 `_PS`，B 侧保留原 SFP 名和 3.3 V 上拉；通道 7/8 NC；C260/C261 本地各 100 nF |
| R138 | 0603WAF4700T5E / C23179 | DONE 外部 470 Ω 上拉，补足原 LED 和 FTDI sense 对内部弱上拉的负载，不依赖未证实的 FPGA 配置位 |
| X1 / C153 / C154 | YJXTX503225M2LDCE1T / C5179696；33 pF C0G / C1562 ×2 | PHY 25 MHz，CL20 pF，ESR≤30 Ω；实际频偏仍须实板测量 |

U24 的 EN 保持器件规范允许的浮空/NC（内部上拉启动），**不要再次接到依赖其自身输出的 POWER_EN**。U7 的四颗 12/24 mil 散热过孔完整保留。内置 FTDI USB-JTAG 与 SW10 隔离及外部 J4 JTAG 均保留。

新增 54 颗 U1 分域去耦的逐针角色见 `90_Archive/layout_routing_20261019/pdn_completion_plan.json`，全部已落位，不是待添加清单。严格原理图 DRC 13 页零项、源/PCB 逐针差异 0；此证据不等于实板上电或 SI 仿真通过。

## 2026-10-19 活动工程恢复记录

当前工程曾缺失一批 10 月 17 日已保存的修复，现以真实商城对象重新创建并同步到 PCB；不是手改供应商/型号字段。最新状态优先于下方历史条目：

| 位号 | 商城编号 / 型号 | 当前用途 |
|---|---|---|
| U34 | C131941 / TPS22918DBVR | MicroSD 卡电源时序，C150=10 nF |
| U33 | C19653 / TPS3808G01DBVR | FPGA core PG 与 GTP AVCC 联锁，CT 显式 NC |
| U13 | C2866903 / TLV75512PDRVR | GTP AVTT 1.2 V，真实 WSON-6+EP |
| U17 | C2876311 / TLV75510PDRVR | GTP AVCC 1.0 V，真实 WSON-6+EP |
| SW1 | C698216 / SS-12D01-G3 | SD/QSPI 启动选择，保留独立 SW10 JTAG 隔离 |
| R127–R133、R114 | C25765 / 0402WGF2002TCE | 20 kΩ 启动绑带/PHY reset 下拉 |
| C144/C145/C148/C146 | C14663 / CC0603KRX7R9BB104 | 100 nF 参考时钟隔直及去耦 |
| C47/C48 | C1548 / 0402CG150J500NT | 15 pF、C0G、0402；替代误用的 27 pF |
| L1 | C696488 / MPIT6045-2R2M-LF | TPS62162 的 2.2 µH 输出电感 |
| C3 | C45783 / CL21A226MAQNNNE | TPS62162 的 22 µF 输出电容 |
| C16 | C307512 / CL10C821JB8NNNC | DDR 补偿电容 820 pF，DDR_COMP→GND |

历史 C513722 经本次实际商城查询为 **01005** 的 15 pF，不符合本板手焊及原 0402 位置，故没有直接照搬旧登记。完整源项目、逐脚网表和图纸在 `90_Archive/u34_drc_fix_20261018/`。

## U1 — Zynq-7000 SoC

| 字段 | 已验证值 |
|---|---|
| 位号 | `U1` |
| 功能 | Zynq-7000 SoC |
| 器件型号 | `XC7Z015-2CLG485I` |
| 制造商 | `AMD/XILINX(赛灵思)` |
| 制造商编号 | `XC7Z015-2CLG485I` |
| 供应商 | `LCSC` |
| 供应商编号 | `C1522056` |
| 封装 | `FPBGA-484_L19.0-W19.0-R22-C22-P0.80-BL` |
| 多部件 | 连续放置 `U1.1`、`U1.2`、`U1.3`、`U1.4`；库对象分别自动显示为 `XC7Z015-2CLG485I.1` 至 `.4` |
| 来源 | 嘉立创EDA专业版 → 立创商城，搜索 `XC7Z015`，第 3 个结果直接放置 |
| 放置页 | `01_Chip_Bank500_501` |
| 当前状态 | 四个子部件已连续放置并整理在 `01_Chip_Bank500_501` 的 A2 页面；未修改器件身份属性；JTAG、QSPI、SDIO 和 Bank 电源跨页网络已接入。2026-10-16 按 AMD UG865 Table 1-5 将 G12/RSVDGND 接入 GND，实时网表回读非 NC |

## U2/U3 — DDR3L SDRAM

| 字段 | 已验证值 |
|---|---|
| 位号 | `U2`, `U3` |
| 功能 | 2 Gbit DDR3L SDRAM；两颗组成 32-bit DDR3L 子系统 |
| 器件型号 | `MT41K128M16JT-125:k` |
| 制造商 | `micron(美光)` |
| 制造商编号 | `MT41K128M16JT-125:k` |
| 供应商 | `LCSC` |
| 供应商编号 | `C36513` |
| 封装 | `FBGA-96_L8.0-W14.0_TL` |
| 库对象 | `libraryUuid=0819f05c4eef4c71ace90d822a990e87`; `uuid=052b391044184f83aa808f6ac1dc4860`; `symbolUuid=7615ffaf322649ec844b401f5f6da50f` |
| 来源 | 嘉立创EDA专业版 API 的 `lib_Device.search("MT41K128M16JT")`，按 `supplierId=C36513` 选中真实库对象后直接创建 |
| 放置页 | `02_Chip_Bank502_DDR` |
| 当前状态 | U2/U3 均为真实 LCSC `C36513` 器件，各 96 脚、90 个活动脚和 6 个原生 NC；DQ/DM/DQS 字节 lane 已按 Micron Rev. I 核对；未修改型号、制造商、封装或库 UUID |

DDR ZQ 校准端接：`R14/R15` 均为真实 LCSC `C25094`（`0402WGF2400TCE`，UNI-ROYAL，240 Ω ±1%，`R0402`，libraryUuid=`0819f05c4eef4c71ace90d822a990e87`，objectUuid=`68f72db6b17649baa025fe8e4d55f8f2`）。`R14` 放置于 U2 ZQ 支路，1 脚接 `U2_DDR_ZQ`、2 脚接 `GND`；`R15` 放置于 U3 ZQ 支路，1 脚接 `U3_DDR_ZQ`、2 脚接 `GND`。两颗器件均按真实库对象创建，未编辑器件身份属性。

#### P2 DDR3L 本地 VDDQ 旁路（2026-10-17）

- `C110–C141` 共 32 颗，全部从嘉立创官方系统库创建：LCSC `C180835`、Kyocera AVX `06033C473KAT2A`、47nF ±10%、25V、X7R、`C0603`；器件/封装/供应商字段未手工改写。
- U2、U3 各 16 颗，按 Micron/ALINX 参考分组在对应 DDR 器件上下方；64 个电容脚均由官方制造网表核实为 pin1=`DDR_VDDQ_1V35`、pin2=`GND`。每组使用本地同名 VDDQ/GND 标识，不跨页拉长回路线。
- 这是原理图级旁路网络和分组记录，不等于 PCB 上已验证电容实际靠近电源焊盘；PCB 布局时仍须按器件数据手册与回流路径要求就近落位。

## U4 — QSPI NOR Flash

| 字段 | 已验证值 |
|---|---|
| 位号 | `U4` |
| 功能 | QSPI 启动/配置 Flash |
| 器件型号 | `W25Q128JVSIQ` |
| 制造商 | `Winbond(华邦)` |
| 制造商编号 | `W25Q128JVSIQ` |
| 供应商 | `LCSC` |
| 供应商编号 | `C97521` |
| 封装 | `SOIC-8_L5.3-W5.3-P1.27-LS8.0-BL` |
| 来源 | 嘉立创EDA专业版真实库对象，按 `supplierId=C97521` 直接创建 |
| 放置页 | `06_Boot_Storage_Debug` |
| 当前状态 | 实际8-pin符号与QSPI_CS_N/DQ0..3/CLK管脚网表已读回，VCC pin8接 `PWR_3V3_FB`、GND pin4接GND；已新增真实LCSC `C148=C14663/CC0603KRX7R9BB104`、100nF±10%/50V/X7R/C0603本地旁路。`MIO[8:2]`七个20kΩ外部绑带已补齐：MicroSD为默认启动，SW1 pin1可选QSPI恢复启动；`QSPI_CS_N`只有U1.A22/MIO1与U4.1，AMD UG585规定MIO0:1在POR为3态弱上拉，且SoC Bank0与U4.VCC共接`PWR_3V3_FB`，故Winbond `/CS`随VCC爬升，不额外加外部电阻。当前页严格DRC通过。详见下方绑带表及AMD UG585 v1.15 |

## PS 启动模式绑带（MIO2–MIO8）

AMD UG585 要求 MIO[8:2] 每脚外接20kΩ上拉或下拉，POR释放后采样。当前实际网络将默认启动设为SD，pin1选择QSPI恢复；所有电阻均为立创系统库真实器件 `C25765 / 0402WGF2002TCE / 20kΩ ±1% / R0402`，未手改器件属性。

| 位号 | MIO/功能 | 连接与作用 |
|---|---|---|
| `R127` | MIO2 / BOOT_MODE[3] | `QSPI_DQ0→20kΩ→PWR_3V3_FB`，绑带1 |
| `R128` | MIO3 / BOOT_MODE[1] | `QSPI_DQ1→20kΩ→GND`，绑带0 |
| `R129` | MIO5 / BOOT_MODE[0] | `QSPI_DQ3→20kΩ→GND`，绑带0，JTAG cascade |
| `R130` | MIO6 / BOOT_MODE[4] | `QSPI_CLK→20kΩ→GND`，绑带0，PLL启用 |
| `R131` | MIO8 / VMODE[1] | `USB_PHY_RESET_N→20kΩ→PWR_3V3_FB`，绑带1；MIO8属Bank0输入域，3.3V上拉亦保证U27 A侧有效高电平 |
| `SW1` | MIO4 / BOOT_MODE[2] | 真实立创 `C698216 / SS-12D01-G3` 1P2T；pin2接 `QSPI_DQ2` 公共端，pin3经R132上拉=SD(1)，pin1经R133下拉=QSPI(0) |
| `R132` | SW1 pin3 / SD | `SW1.3→20kΩ→PWR_3V3_FB` |
| `R133` | SW1 pin1 / QSPI recovery | `SW1.1→20kΩ→GND` |
| `R114` | MIO7 / VMODE[0] / Ethernet reset | `ETH_PHY_RESET_N→20kΩ→GND`；Bank0=3.3V选择0，启动时保持RTL8211E复位，FSBL需主动释放 |

默认SD绑带为 `BOOT_MODE[3:1]=110`；SW1 pin1选择QSPI时为 `100`。开关位置按库符号/封装的pin编号标注，不以未验证的杠杆朝向作为依据。固件仍须在启动后释放 `ETH_PHY_RESET_N`，并遵守PHY复位等待时间。

## J3 — MicroSD 卡座

| 字段 | 已验证值 |
|---|---|
| 位号 | `J3` |
| 功能 | 原生 MicroSD 卡座 |
| 器件型号 | `TF-015` |
| 制造商编号 | `SOFNG(硕方) / TF-015` |
| 供应商 | `LCSC` |
| 供应商编号 | `C113206`；2026-10-18 查询库存 19,055 |
| 封装 | `TF-SMD_TF-015`，含两个约 Ø1 mm 定位挖槽 |
| 来源 | 商城 C113206 真实器件；符号、封装、3D 模型均随器件创建，已同步原理图和 PCB |
| 3D 模型 | `5b4be50223494db9bf5c92b2cb3c1375` / `TF-SMD_L14.8-W14.5-H1.9-P1.1` |
| 放置页 | `06_Boot_Storage_Debug` |
| 当前状态 | 1–8 接原 SD 功能网络，9/CD 显式 NC，10–13 接 GND；卡检测功能未启用。PCB 开口朝右并贴板边；全网表逐脚比较原理图/PCB差异0，本轮原理图严格DRC返回空列表。旧登记表下述 U34/SW1 方案与当前活动网表不一致，不据此宣称已实现对应供电/启动切换功能，需另行对账 |

### 2026-10-18：板载 USB-JTAG 与外接救援隔离

J5 USB-C → U21 USBLC6-2SC6 → U20 FT2232H 的硬件链已存在；U22 为 EEPROM。新增真实商城 **SW10 / YE DSIC08LSGET / C54953** 八位 SPST 隔离开关，查询库存2,812，带符号、封装和3D模型。为避免混淆历史启动开关 SW1，下载隔离开关使用 SW10 位号。

U20 ADBUS0–7 改接 USBJTAG_* 网络，经 SW10 对应触点接回原 TCK/TDI/TDO/TMS、FTDI_SRST_CTRL、FTDI_PROGRAM_CTRL、FPGA_DONE、FPGA_INIT_B；八对触点为1↔16至8↔9，并已核对 PCB 同列对向焊盘。J4 目标侧引脚与网络保持原状。**断电后切换：SW10 全部 ON 使用板载USB下载；全部 OFF 使用外接J4**，同时避免两个驱动器争用。OFF 隔离的是调试信号，不保证能救援 FTDI 电源短路等整板供电故障。

本轮未进行实板 USB 枚举、EEPROM 编程或真实下载，不能据硬件存在宣称 Vivado 已识别。旧段落中“共享且只能择一”是修改前状态，以本段为准。验证及备份见 `90_Archive/pcie_sd_jtag_20261018/`。

### MicroSD 卡侧 3.3V 受控上电

原 `R80=0Ω` 直接旁路 `PWR_3V3_FB` 与 `SD_CARD_3V3`，现已移除。新开关 U34 是嘉立创系统库真实器件 `TPS22918DBVR / C131941`，未改器件身份：`VIN=PWR_3V3_FB`、`ON=PWR_1V8`、`GND=GND`、`CT=SD_CARD_CT`，`QOD` 与 `VOUT` 同接 `SD_CARD_3V3`。C149=`C107443/1µF` 为输入旁路，C150=`C323573/10nF` 为 CT 定时电容，C151=`C19702/10µF` 为卡侧储能；C150 回 GND，C151 接 `SD_CARD_3V3/GND`。当前制造网表确认 `SD_CARD_3V3` 连接 J3.4、U26.VCCB0/VCCB1、U34.QOD/VOUT 与 C151.2；U26.VCCA 和 U34.ON 均接 `PWR_1V8`。TI：[TPS22918](https://www.ti.com/lit/ds/symlink/tps22918.pdf)、[TXS02612](https://www.ti.com/lit/ds/symlink/txs02612.pdf)。电气依据、DRC边界与恢复点见验证报告第137节。

## J4 — JTAG 连接器

| 字段 | 已验证值 |
|---|---|
| 位号 | `J4` |
| 功能 | 10-pin 1.27 mm JTAG |
| 器件型号 | `FTSH-105-01-F-D-K` |
| 制造商编号 | `FTSH-105-01-F-D-K` |
| 供应商 | `LCSC` |
| 供应商编号 | `C9900011230` |
| 封装 | `CONN-TH_10P-P1.27_FTSH-105-01-F-D-K` |
| 来源 | 嘉立创EDA专业版真实库对象，按 `supplierId=C9900011230` 直接创建 |
| 放置页 | `06_Boot_Storage_Debug` |
| 当前状态 | TMS/TDI/TDO/TCK、GND 和 J4.2 目标参考脚均已接入；J4.2 当前网名为 `PWR_3V3_FB`。J4 与板载 U20 共用 JTAG 网络，外部调试器与板载 FTDI 不可同时驱动 |

## U20/U22 — 板载 FTDI USB-JTAG/UART

| 位号 | 器件型号 | LCSC | 封装 | 状态 |
|---|---|---|---|---|
| `U20` | `FT2232HL-REEL` | `C27882` | `LQFP-64_L10.0-W10.0-P0.50-LS12.0-TL` | ADBUS0–3 接 JTAG_TCK/TDI/TDO/TMS，ADBUS4/5 接目标复位/配置控制，ADBUS6/7 监控 DONE/INIT_B；BDBUS0/1 接 UART_RXD/TXD |
| `X6` | `C1985574` | `ABM10AIG-12.000MHZ-4Z-T3`，Abracon | `2520/4-SMD` | 12MHz 晶体，CL=10pF、频率容差±30ppm、稳定度±50ppm、工作温度−40…+125°C；pin1→FTDI_XTAL_OSCI、pin3→FTDI_XTAL_OSCO，pin2/4→GND。用户确认板级环境−20…+40°C。 [Abracon](https://abracon.com/parametric/crystals/ABM10AIG-12.000MHZ-4Z-T3) |
| `C47`, `C48` | `C513722` | `CC0100JRNPO6BN150`，Yageo | `C01005`（01005） | 15pF±5%、10V、C0G/NP0；分别由 FTDI_XTAL_OSCI/OSCO 到 GND。通过嘉立创系统库按 LCSC C号创建，替换原 27pF 器件 |
| `U22` | `93LC46CT-E/ST` | `C2065572` | `TSSOP-8_L4.4-W3.0-P0.65-LS6.4-TL` | 16-bit ORG 选择脚接 3.3 V；2026-10-16 按 FTDI 数据手册修正为 U20.EEDATA→U22.DI 直连、U22.DO→R45(2.2 kΩ)→FTDI_EEDATA，R30(10 kΩ) 从 DO 侧上拉至 3.3 V |
| `R42` | `0402WGF1202TCE` | `C25752` | `R0402` | `12kΩ ±1%`；FT2232H `REF` pin6→GND current-reference resistor, matches FTDI recommendation |
| `R44` | `0402WGF1202TCE` | `C25752` | `R0402` | `12kΩ ±1%`；FT2232H `RESET#` pin14 pull-up via `FTDI_RESET_N→DBG_3V3_FTDI`; replaces the former incorrect pull-down to GND |
| `L4` | `C1017` | `GZ2012D601TF` | `L0805` | 600Ω@100MHz ferrite bead; `PWR_3V3_FB→DBG_3V3_FTDI` shared FTDI 3.3V filter rail |
| `C50–C54` | `C14663` | `CC0603KRX7R9BB104` | `C0603` | Five 100nF±10%, 50V X7R bypass capacitors from `DBG_3V3_FTDI` to GND |
| `C55` | `C19666` | `CL10A475KO8NNNC` | `C0603` | 4.7uF±10%, 16V X5R bulk capacitor on `DBG_3V3_FTDI` to GND |

FT2232H 上电默认双异步串口；软件可在 USB 枚举后通过 FTDI `FT_SetBitMode` 将通道 A 切换为 MPSSE/JTAG。EEPROM 配置内容和主机驱动程序调用不由原理图本身证明；J4 外部调试头与 U20 共享 JTAG 网络，必须择一使用。

晶体负载关系按 `CL≈C1·C2/(C1+C2)+Cstray` 初选。C47/C48=15pF 时，外部等效串联电容为7.5pF；对X6的10pF目标负载，板级/输入寄生的名义目标约2.5pF，需在PCB阶段以短走线布局并重新评估寄生和起振裕量，当前未宣称板级热/时钟实测完成。

## J5 — USB-C 电源与 FTDI 调试连接器

| 字段 | 已验证值 |
|---|---|
| 位号 | `J5` |
| 功能 | USB-C 5 V 输入、CC1/CC2、USB2.0 设备/调试数据；仅 SBU1/SBU2 显式 NC |
| 器件型号 | `USB3.1TYPE-C16P` |
| 制造商编号 | `USB3.1TYPE-C16P` |
| 供应商 | `LCSC` |
| 供应商编号 | `C9900012665` |
| 封装 | `USB-C-SMD_TYPE-C-16PIN` |
| 来源 | 嘉立创EDA专业版真实库对象，按 `supplierId=C9900012665` 直接创建 |
| 放置页 | `05_Power_Tree` |
| 当前状态 | VBUS、GND、CC 已按真实引脚连接；DP1/DP2 并接 `DBG_USB_D_P`、DN1/DN2 并接 `DBG_USB_D_N`，经 `U21=C7519` USBLC6-2SC6 保护后接板载 `U20=C27882` FT2232H 的 DP/DM；SBU1/SBU2 显式 NC。`U20.ADBUS0–3` 驱动 JTAG，`BDBUS0/1` 为 UART；J4 外部 JTAG 与 U20 共用 JTAG 网，不能同时接两个驱动器。当前 VBUS 路径为 `J5→F1=C669443 (1206FT 5A 一次性薄膜保险)→USB_VBUS_FUSED→U30 TPS25947→USB_VBUS_5V→U25 TPS2121 IN1→VBUS_5V`；`U29=TUSB320LAIRWBR` 的 PORT 低设为 UFP、使用内部 Rd，`R115=C25799/0402WGF9093TCE` 的 `909kΩ±1%` 串接 `USB_VBUS_FUSED→USB_VBUS_DET→U29.4`，满足 TI 推荐 855–920kΩ；外置 `R9/R10` 不属于当前网表。D1=C78395 为 VBUS TVS。FTDI EEPROM 内容与主机端 MPSSE/驱动配置仍属固件/制造阶段验证，不是缺失的原理图硬件 |

## U5 — 3.3 V Buck

| 字段 | 已验证值 |
|---|---|
| 位号 | `U5` |
| 功能 | 5 V 输入到 3.3 V 的固定输出 Buck 候选 |
| 器件型号 | `TPS62162DSGR` |
| 制造商 | `TI(德州仪器)` |
| 制造商编号 | `TPS62162DSGR` |
| 供应商 | `LCSC` |
| 供应商编号 | `C40256` |
| 封装 | `WSON-8_L2.0-W2.0-P0.50-TL-EP` |
| 来源 | 嘉立创EDA专业版真实库对象，按 `supplierId=C40256` 直接创建 |
| 放置页 | `05_Power_Tree` |
| 当前状态 | 固定3.3V版本；FB pin5→GND、VOS pin6→`PWR_3V3_FB`，按TI建议无需外部COMP网络。L1=`C696488/MPIT6045-2R2M-LF`、C3=`C45783/CL21A226MAQNNNE`；2.2µH+22µF输出电容符合TI推荐LC组合。C1=22µF、C2=10µF输入；P5与九页严格DRC通过。实际偏置有效电容、瞬态和PCB环路波形仍需板级验证 |

## U6 — DDR 1.35 V Buck 候选

| 字段 | 已验证值 |
|---|---|
| 位号 | `U6` |
| 功能 | DDR3L 1.35 V 可调 Buck 候选 |
| 器件型号 | `TPS54320RHLT` |
| 制造商 | `TI(德州仪器)` |
| 制造商编号 | `TPS54320RHLT` |
| 供应商 | `LCSC` |
| 供应商编号 | `C2070607` |
| 封装 | `VQFN-14_L3.5-W3.5-P0.50-TL-EP_TPS54622RHLT` |
| 来源 | 嘉立创EDA专业版真实库对象，按 `supplierId=C2070607` 直接创建 |
| 放置页 | `05_Power_Tree` |
| 当前状态 | 已使用真实 TPS54320RHLT 系统库件；`L2=C486579`、`C4/C6` 接入 `DDR_VDDQ_1V35`；`C10` 跨 `DDR_BOOT/SW_DDR`，`C11` 跨 `DDR_SS/GND`，`C12` 跨 `VBUS_5V/GND`；`R5/R6` 反馈分压、`R7` 设频。COMP 为 TI Type2A + Type3 结构：R8=750Ω、C15=15nF串联至GND，C16=820pF并联于整个COMP支路至GND，C17=470pF跨R5作前馈。按TI一阶公式，目标Rcomp≈715Ω、C15零点≈14.1kHz、C16高频极点≈259kHz、C17前馈角频率≈49.7kHz；实际环路增益、相位裕度与DDR负载瞬态仍需仿真/PCB实测 |

## U7 — DDR VTT 终端稳压器

| 字段 | 已验证值 |
|---|---|
| 位号 | `U7` |
| 功能 | DDR3L VTT/VREF 终端稳压器 |
| 器件型号 | `TPS51200DRCR` |
| 制造商 | `TI(德州仪器)` |
| 制造商编号 | `TPS51200DRCR` |
| 供应商 | `LCSC` |
| 供应商编号 | `C34771` |
| 封装 | `WSON-10_L3.0-W3.0-P0.50-BL-EP` |
| 来源 | 嘉立创EDA专业版真实库对象，按 `supplierId=C34771` 直接创建 |
| 放置页 | `05_Power_Tree` |
| 当前状态 | 实际 pin 已读回；`VIN→PWR_3V3_FB`、`VLDOIN→DDR_VDDQ_1V35`、`REFIN` 由10kΩ/10kΩ分压得到0.675V、`VO/VOSNS→DDR_VTT_0V675`；C25=1µF/C24=100nF在VIN轨，C4=22µF/C6=100nF在VLDOIN轨，C5/C13/C14为三颗10µF VTT输出电容（30µF名义值），C23=100nF去耦REFOUT。EN由VIN同轨经R67=10kΩ串联供电；原5V POWER_EN分压及R81下拉已移除，避免EN高于VIN。PGOOD经R13=10kΩ上拉至稳定PWR_3V3_FB。DDR_VTT_PG当前只有本页监测端口、没有SoC/连接器负载，保留为诊断网但不声称软件监控。23个40.2Ω端接支路同时同向导通的最坏静态估算 `I≈0.390A`、含TI≤5mW内部控制损耗 `P≈0.268W`；以TI θJA=84.6°C/W和TA=40°C作JEDEC标准板首筛，Tj≈62.7°C。板级铜面/热焊盘过孔、有效电容和瞬态仍需PCB/实测复核 |

## P5 — 电源树外围（已真实放置）

| 位号 | LCSC | 真实库对象 | 封装 | 网络/用途 |
|---|---|---|---|---|
| `C1`, `C3`, `C4` | `C45783` | `CL21A226MAQNNNE`，Samsung | `C0805` | `22uF` 储能；分别跨 `VBUS_5V` 输入、`PWR_3V3_FB` Buck输出、`DDR_VDDQ_1V35` 到 `GND` |
| `C2`, `C5`, `C7`, `C9`, `C13`, `C14` | `C19702` | `CL10A106KP8NNNC`，Samsung | `C0603` | `10uF` 输入/去耦/DDR VTT 输出；分别接入 `VBUS_5V`、`DDR_VTT_0V675`、`HDMI_CORE_1V8` 与 `GND`；`C5/C13/C14` 并联在 DDR_VTT 输出 |
| `C6`, `C8` | `C14663` | `CC0603KRX7R9BB104`，YAGEO | `C0603` | `100nF` 高频去耦；分别接入 `DDR_VDDQ_1V35`、`HDMI_CORE_1V8` 与 `GND` |
| `C10`, `C12` | `C14663` | `CC0603KRX7R9BB104`，YAGEO | `C0603` | `100nF` 支持/输入去耦；`C10` 跨 `DDR_BOOT`、`SW_DDR`，`C12` 跨 `VBUS_5V`、`GND` |
| `C11` | `C323573` | `MT18B103K250CT`，Walsin | `C0603` | `10nF` TPS54320 软启动电容；跨 `DDR_SS`、`GND` |
| `R5` | `C100514` | `CR0402FF6811G`，LIZ | `R0402` | `6.81kΩ ±1%`；TPS54320 反馈上臂，`DDR_VDDQ_1V35→DDR_VDDQ_1V35_FB` |
| `R6` | `C25744` | `0402WGF1002TCE`，UNI-ROYAL | `R0402` | `10kΩ ±1%`；TPS54320 反馈下臂，`DDR_VDDQ_1V35_FB→GND`；按 0.8 V 基准计算 VOUT≈1.345 V |
| `R7` | `C25741` | `0402WGF1003TCE`，UNI-ROYAL | `R0402` | `100kΩ ±1%`；TPS54320 `RT/CLK` 设频，`DDR_RT→GND`，目标约 480kHz |
| `R8` | `C25132` | `0402WGF7500TCE`，UNI-ROYAL | `R0402` | `750Ω ±1%`；TPS54320 COMP 主补偿电阻，`DDR_COMP→DDR_COMP_RC` |
| `R14`, `R15` | `C25094` | `0402WGF2400TCE`，UNI-ROYAL | `R0402` | `240Ω ±1%`；DDR3L ZQ 校准端接，`U2_DDR_ZQ→GND`、`U3_DDR_ZQ→GND` |
| `R11`, `R12` | `C25744` | `0402WGF1002TCE`，UNI-ROYAL | `R0402` | 各 `10kΩ ±1%`；实时网表为 `U5.PG→R11→DDR_PG←U6.PWRGD`，R12 将 `DDR_PG` 上拉至 `DDR_VDDQ_1V35`；U5/U6 的 PG 均为开漏，故构成两路 Power-Good 的电阻式 AND/级联，`PWR_3V3_PG` 高电平约为 `1.35V`，用于 U28.ON 且高于 TPS22918 的 `VIH(min)=1.0V`。这不是 R11 单独上拉到 `PWR_3V3_FB`。 |
| `R13` | `C25744` | `0402WGF1002TCE`，UNI-ROYAL | `R0402` | `10kΩ ±1%`；TPS51200 开漏 `PGOOD` 上拉至稳定 `PWR_3V3_FB`（VIN同轨），不再上拉到0.675V VTT；`DDR_VTT_PG` 当前无 SoC/连接器负载，按保留的测量/诊断网记录 |
| `F1` | `C669443` | `1206FT 5A`，Skygate | `F1206` | USB-C VBUS 串联一次性薄膜保险；`USB_VBUS_RAW→USB_VBUS_FUSED`；非自恢复保险。U30 最高配置限流约 2.51A，低于该保险建议持续工作电流下限 3.75A |
| `R115` | `C25799` | `0402WGF9093TCE`，UNI-ROYAL | `R0402` | `909kΩ ±1%, 62.5mW`；TUSB320 UFP 的 VBUS 检测分压/限流电阻，`USB_VBUS_FUSED→USB_VBUS_DET→U29.4`；有效值在 TI 855–920kΩ 范围内 |
| `C15` | `C1596` | `0603B153K500NT`，FH（风华） | `C0603` | `15nF`；COMP 主补偿电容，`DDR_COMP_RC→GND` |
| `C16` | `C307512` | `CL10C821JB8NNNC`，Samsung | `C0603` | `820pF ±5%, 50V, C0G`；TPS54320 Type2A 高频 pole 电容，跨 `DDR_COMP→GND` |
| `C17` | `C36252` | `0603CG471J500NT`，FH（风华） | `C0603` | `470pF C0G`；反馈前馈/高频稳定性候选，跨 `DDR_VDDQ_1V35→DDR_VDDQ_1V35_FB` |
| `C23` | `C14663` | `CC0603KRX7R9BB104`，YAGEO | `C0603` | `100nF`；TPS51200 `REFOUT` 去耦，`C23.1→DDR_VTT_REF`、`C23.2→GND`；按 TI 数据手册要求补齐 |
| `L11` | `C113030` | `BLM18SG121TN1D`，Murata | `L0603` | 磁珠 `120Ω@100MHz`、额定 3A；`HDMI_CORE_1V8→HDMI_AVCC_1V8`，为 SiI9134 AVCC18 提供滤波后的 1.8V 来源 |
| `C97` | `C45783` | `CL21A226MAQNNNE`，Samsung | `C0805` | `22µF ±20%, 25V, X5R`；`HDMI_AVCC_1V8→GND` 滤波后级储能/去耦 |
| `C98` | `C14663` | `CC0603KRX7R9BB104`，YAGEO | `C0603` | `100nF ±10%, 50V, X7R`；`HDMI_AVCC_1V8→GND` 高频去耦 |
| `C99`, `C100` | `C53547` | `0402CG102J500NT`，风华 | `C0402` | 各 `1nF ±5%, 50V, C0G`；`HDMI_AVCC_1V8→GND` 高频去耦 |
| `L12` | `C113030` | `BLM18SG121TN1D`，Murata | `L0603` | `120Ω@100MHz`、3A；`HDMI_CORE_1V8→HDMI_PLL1_1V8`，为 U10.PVCC1 滤波 |
| `C101` | `C19702` | `CL10A106KP8NNNC` | `C0603` | `10µF ±10%, 10V, X5R`；`HDMI_PLL1_1V8→GND` |
| `C102` | `C14663` | `CC0603KRX7R9BB104`，YAGEO | `C0603` | `100nF ±10%, 50V, X7R`；`HDMI_PLL1_1V8→GND` |
| `C103` | `C53547` | `0402CG102J500NT`，风华 | `C0402` | `1nF ±5%, 50V, C0G`；`HDMI_PLL1_1V8→GND` |
| `L13` | `C113030` | `BLM18SG121TN1D`，Murata | `L0603` | `120Ω@100MHz`、3A；`HDMI_CORE_1V8→HDMI_PLL2_1V8`，为 U10.PVCC2 滤波 |
| `C104` | `C19702` | `CL10A106KP8NNNC` | `C0603` | `10µF ±10%, 10V, X5R`；`HDMI_PLL2_1V8→GND` |
| `C105` | `C14663` | `CC0603KRX7R9BB104`，YAGEO | `C0603` | `100nF ±10%, 50V, X7R`；`HDMI_PLL2_1V8→GND` |
| `C106` | `C53547` | `0402CG102J500NT`，风华 | `C0402` | `1nF ±5%, 50V, C0G`；`HDMI_PLL2_1V8→GND` |
| `U12` | `C7519` | `USBLC6-2SC6`，ST | `SOT-23-6` | USB2.0 双路 ESD；1/6 脚→`USB2_D_P`，3/4 脚→`USB2_D_N`，2/5 脚→`GND` |
| `D1` | `C78395` | `P6SMB6.8CA/TR13`，Brightking | `SMB` | 双向 5.8 V TVS；跨 `VBUS_5V→GND`，作为 USB-C 后级 VBUS 浪涌/ESD 保护 |
| `L1` | `C696488` | `MPIT6045-2R2M-LF`，microgate | `IND-SMD_L6.0-W6.0_MPIT6045` | `2.2uH ±20%`、额定电流 `4.6A`、DCR `14mΩ`；`SW_3V3→PWR_3V3_FB`，与C3=22uF匹配U5推荐LC组合 |
| `L2` | `C486579` | `MPIT6045-4R7M-LF`，microgate | `IND-SMD_L6.0-W6.0_MPIT6045` | `4.7uH ±20%`、额定电流 `3.3A`；`SW_DDR→DDR_VDDQ_1V35` |
| `R67` | `C25804` | `0603WAF1002T5E`，UNI-ROYAL | `R0603` | `10kΩ ±1%` 串联使能：`PWR_3V3_FB→R67→U7.EN/DDR_VTT_EN`；VIN 与 EN 同轨，R81 接地分压器已删除 |
| `R71` | `0402WGF0000TCE` | `C17168` | `R0402` | 真实 0 Ω 默认使能链；`VBUS_5V→R71→POWER_EN` 仍驱动 6 个直接 EN；U7.EN 不再由5V POWER_EN驱动；U13.EN 已从 POWER_EN 分离并由 GTP AVTT 联锁控制；U24.EN 使用数据手册允许的内部上拉独立默认使能 |
| `U13` | `C2866903` | `TLV75512PDRVR`，TI | `WSON-6-EP(2x2)` | 真实系统库器件；`1 OUT→GTP_AVTT_1V2`、`2/5 NC`、`3 GND`、`4 EN→GTP_AVTT_EN`、`6 IN→VBUS_5V`、`7 EP→GND`。替代 DBV/SOT-23-5；输入 C30=10µF/C31=100nF、输出 C32=10µF/C33=100nF。用户已确认 TA,max=40°C；按 5.25V 高线与 178mA XPE 代理、DRV JEDEC θJA=100.2°C/W，首阶 Tj≈112°C。板级热阻及代理电流仍需 PCB 热验证。
| `U17` | `C2876311` | `TLV75510PDRVR`，TI | `WSON-6-EP(2x2)` | 真实系统库对象；`1 OUT→GTP_AVCC_1V0`、`2/5 NC`、`3 GND`、`4 EN→POWER_EN`、`6 IN→PWR_3V3_FB`、`7 EP→GND`；WSON 热焊盘接地。TI TLV755P 对 EN 推荐范围至5.5V、绝对最大6V；本板5V POWER_EN高线按5.25V筛查在范围内，故无需因EN高于3.3V VIN改网。按40°C和DRV JEDEC θJA=100.2°C/W，272mA XPE代理Tj≈103°C；四路均按5Gb/s的306mA保守情形约111°C。实际PCB热阻及XPE静态/启动负载仍需验证。
| `U33` | `C19653` | `TPS3808G01DBVR`，TI | `SOT-23-6` | 真实低静态电流可编程阈值监控器；`VDD→PWR_3V3_FB`、`GND→GND`、`SENSE←R124/R125`、`MR←FPGA_CORE_PG`、开漏 `RESET#→GTP_AVTT_EN`；CT开路按TI数据手册为20ms典型上电释放延时，pin4显式NC |
| `R124` | `C25808` | `0603WAF1203T5E`，UNI-ROYAL | `R0603` | `120kΩ ±1%`；GTP_AVCC 监控分压上臂，`GTP_AVCC_1V0→U33.SENSE` |
| `R125` | `C25803` | `0603WAF1003T5E`，UNI-ROYAL | `R0603` | `100kΩ ±1%`；GTP AVCC 监控分压下臂，`U33.SENSE→GND` |
| `R126` | `C25804` | `0603WAF1002T5E`，UNI-ROYAL | `R0603` | `10kΩ ±1%`；上拉 `GTP_AVTT_EN` 至 `PWR_3V3_FB`，U33.RESET# 可开漏拉低并控制 U13.EN |
| `C146` | `C14663` | `CC0603KRX7R9BB104`，YAGEO | `C0603` | `100nF ±10%, 50V, X7R`；U33.VDD 本地去耦，`PWR_3V3_FB→GND` |
| `C147` | `C1588` | `CL10B102KB8NNNC`，Samsung | `C0603` | `1nF ±10%, 50V, X7R`；TPS3808G01 SENSE 输入滤波，`U33.SENSE→GND` |

以上器件均通过真实 LCSC/EasyEDA 库对象直接创建，未通过属性编辑伪造型号、制造商或封装；新增的 HDMI 滤波支路及 USB-C 电源路径已逐脚读回。USB-C 的 CC Rd 由 U29=TUSB320 内部实现，不能将已从当前网表移除的 R9/R10 继续列为外置 Rd。F1 是一次性 5A 薄膜保险，USB 后级限流、额定电流和器件资料已核对；实板热行为和入口保护布局仍由 PCB 阶段验证。

## 页1：PS 复位监控

| 位号 | 器件型号 | LCSC | 封装 | 真实库对象与连接 |
|---|---|---|---|---|
| `U23` | `TCM811TERCTR` | `C9900000854` | `SOT-143-4` | 真实电源监控器；`GND→GND`、`RESET#→PS_POR_B`、`MR#/VDD→PWR_3V3_FB`；官方网表确认 `PS_POR_B` 连接 U1 与 U23 |

## 页3：PL IO / FPGA_DONE 状态指示

| 位号 | 器件型号 | LCSC | 封装 | 真实库对象与连接 |
|---|---|---|---|---|
| `R19` | `AC0603FR-07698RL` | `C144640` | `R0603` | `libraryUuid=0819f05c4eef4c71ace90d822a990e87`；device UUID `4e5980da1a67415c8d0dd717151a1155`；原理图 primitive `afc08d04205fc363`；698 Ω ±1%，`pin1→FPGA_DONE`、`pin2→FPGA_DONE_LED_A` |
| `D5` | `LTST-C191KRKT` | `C125099` | `LED0603-RD` | `libraryUuid=0819f05c4eef4c71ace90d822a990e87`；device UUID `ab7dc9484f24418ca70e41458f0e53f7`；原理图 primitive `67683b4e1d24e2e4`；红色 0603 LED，`pin2(+)→FPGA_DONE_LED_A`、`pin1(-)→GND` |

该块使用真实库对象直接创建，未编辑器件身份属性；结构为 `FPGA_DONE → R19(698 Ω) → D5 → GND`。两个跨页/电源网口均由非零长度实体导线接入，已逐脚读回。

## 页7：Ethernet / USB2.0

| 位号 | 器件型号 | LCSC | 封装 | 状态 |
|---|---|---|---|---|
| `U8` | `RTL8211E-VL-CG` | `C7435390` | `TQFN-48_L6.0-W6.0-P0.40-TL-EP4.4` | 当前真实立创库器件；49 pins，显式 NC 为 12/20/33/46；RGMII I/O 电源 pin15/21=`PWR_1V8`，AVDD33/DVDD33/VDDREG 脚全部改接软启动本地网 `ETH_PHY_3V3`；MDI、RGMII、MDIO、复位、晶振和 strap 已逐脚回读 |
| `R114` | `0402WGF2002TCE` | `C25765` | `R0402` | 真实20kΩ±1%绑带；`ETH_PHY_RESET_N→GND`，将 U1.D18/MIO7 采样为0并在PS软件释放前保持 PHY reset；固件需保证低电平至少10ms，释放后至少30ms再访问MDIO |
| `U28` | `TPS22918DBVR` | `C131941` | `SOT-23-6_L2.9-W1.6-P0.95-LS2.8-BR` | 真实 TI 可调斜率负载开关；`VIN→PWR_3V3_FB`、`ON→PWR_3V3_PG`、`VOUT/QOD→ETH_PHY_3V3`、`CT→C91`、GND→GND；使用 main 3.3V PG 确保输入先稳定再启动 PHY 轨 |
| `C90` | `0603B105K100CT` | `C107443` | `C0603` | 真实 1µF、10V、X7R 输入旁路电容，`PWR_3V3_FB→GND`，配合 U28 |
| `C91` | `CC0603KRX7R8BB472` | `C505480` | `C0603` | 真实 4.7nF、25V、X7R 定时电容，U28.CT→GND；TI 表列 VIN=3.3V 时典型 10–90% 输出上升约 7.98ms |
| `U9` | `USB3320C-EZK-TR` | `C132156` | `QFN-32_L5.0-W5.0-P0.50-BL-EP3.4` | 真实库对象；ULPI/USB/电源/复位/时钟均已接入；U9.12/U9.15/U9.16/U9.23 为显式 NC，U9.25/U9.26 已分别接 `USB_XO`/`USB_REFCLK`；U9.17/CPEN 接 `USB_VBUS_EN`、U9.22/VBUS 接 `USB_PHY_VBUS` |
| `J6` | `RB1-125B8G1A` | `C363353` | `RJ45-TH_RB1-125B8G1A` | UDE真实嘉立创库器件，16/16脚已逐脚回读：R1=CT，R2–R9=四组MDI差分，R10=GND，L1–L4=黄/绿LED；屏蔽脚15/16共接独立`ETH_SHIELD`，不直并信号GND，以保留该型号内置2kV/1nF耦合电容；来源：[制造商数据手册](https://datasheet.lcsc.com/datasheet/pdf/80ae49eb4102d6e2ce53e983ac4f17f6.pdf?productCode=C363353) |
| `D6`, `D7` | `TPD4E02B04QDQARQ1` | `C1973193` | `USON-10_L2.5-W1.0-P0.50-BL` | 真实 TI 四通道高速 ESD 阵列；device UUID `77dcba1deb6b46ea976c3c4be5f0b02e`、library UUID `0819f05c4eef4c71ace90d822a990e87`；D6 分流保护 `ETH_MDI0/1_[P/N]`，D7 分流保护 `ETH_MDI2/3_[P/N]`；两颗的 3/8 脚接 `GND`，6/7/9/10 脚已写入持久化 NC 标志；原理图 primitive 分别为 `0f458e3915f2481d`、`fd38a432cdef37de` |
| `X1` | `X322525MOB4SI` | `C9006` | `CRYSTAL-SMD_4P-L3.2-W2.5-BL` | 真实 25 MHz 晶体；`X1.1→U8.42/ETH_XTAL1`、`X1.3→U8.43/ETH_XTAL2`，2/4 脚接 GND；U8 当前为 RTL8211E-VL-CG |
| `X3` | `24MHz` | `C9900010233` | `CRYSTAL-SMD_4P-L3.2-W2.5-BL` | 真实官方库对象；device UUID `fc08b716dd8048958a7ab59397b621c6`，library UUID `0819f05c4eef4c71ace90d822a990e87`；`X3.1→USB_REFCLK`、`X3.3→USB_XO`、X3.2/X3.4→真实 `GND` 网口；放置对象 UUID `012fee5b447b9446` |
| `C21`, `C22` | `0603N180F500CT` | `C509264` | `C0603` | 两颗真实 18 pF 负载电容；device UUID `9d722fb400284f4fb7099b1a15f07d8a`，library UUID `0819f05c4eef4c71ace90d822a990e87`；C21.1→`USB_REFCLK`、C22.1→`USB_XO`，两颗 2 脚均接真实 `GND` 网口；放置对象 UUID `ace37276b3504fbc` |

| `J13` | `UBA-4R-D14T-4D(LF)(SN)` | `C157903` | `USB-A-TH_UBA-4R-D14T-4D` | 真实 USB-A Host；1 脚→`USB_HOST_VBUS`，2/3 脚→`USB2_D_N/P`，4–7 脚→`GND` |
| `U14` | `TPS2051BDBVR` | `C24593` | `SOT-23-5_L3.0-W1.7-P0.95-LS2.8-BR` | 真实高侧 USB VBUS 开关；IN→`VBUS_5V`，OUT→`USB_HOST_VBUS`，EN→`USB_VBUS_EN`，GND→`GND`，OC# 显式 NC |
| `R20` | `0603WAF1002T5E` | `C25804` | `R0603` | 真实 10 kΩ ±1%、100 mW 串联过压保护电阻；`USB_HOST_VBUS↔USB_PHY_VBUS`，U9.22 使用 `USB_PHY_VBUS`；与 USB3320 Host / external VBUS indicator 模式的 10 kΩ RVBUS 要求一致 |

| `R1`, `R2` | `RC0402FR-0710KL` | `C25744` | `R0402` | 真实 10 kΩ 电阻；组成当前 `PWR_1V8` 到 `GND` 的 `PS_MIO_VREF_0V9` 分压，R2 方向已按实际 pin 坐标修正 |

## 页8：PCIe / SFP

| 位号 | 器件型号 | LCSC | 封装 | 状态 |
|---|---|---|---|---|
| `J7` | `PCIe_X4_PCB_GoldFinger_64P_Standard` | —（项目库机械接口） | `PCIe_X4_PCB_GoldFinger_64P_Standard` | PCIe x4 板边金手指接口，不是插座；64 个 A01–A32/B01–B32 触点、1.00 mm 节距、保留标准 key gap，Top=B/Bottom=A；不进 BOM、转换到 PCB；当前电气使用 x2，未用触点已显式 NC，A09/A10/B08/B10=`NC` |
| `C144`, `C145` | `CC0603KRX7R9BB104` | `C14663` | `C0603` | 两颗真实 YAGEO 100nF ±10%、50V、X7R 电容；分别串接 PCIe Slot REFCLK P/N 与 FPGA `MGTREFCLK0P/N`，host-side nets=`PCIE_REFCLK_P/N_SLOT`，FPGA-side nets=`PCIE_REFCLK_P/N`；按 AMD UG482 与 Zynq-7000 SoC 数据手册 Table 86 补入参考时钟外部 AC 耦合 |
| `J8`, `J9` | `744410010` | `C277674` | `SPF-SMD_744410001` | 两颗真实 MOLEX 20-pin SFP/SFP+ 主机座；当前制造网表确认 20/20 脚与 INF-8074 pin role 一致；库封装名与 MPN 字符串不同，保留原器件库对象，未手改 footprint |
| `R34`, `R35` | `0603WAF4701T5E` | `C23162` | `R0603` | 各自把 `SFP1/2_RATE_SEL` 固定为 GND/低速带宽；MSA 定义 low/open 为 reduced bandwidth |
| `R46`–`R55` | `0603WAF4701T5E` | `C23162` | `R0603` | 两路各五个 4.7kΩ host pull-up：TX_FAULT、LOS、MOD_DEF0/1/2→`PWR_3V3_FB`；MOD_DEF1/2 分别为 SCL/SDA |
| `L5`–`L8` | `SRR6603-1R0ML` | `C1329580` | `IND-SMD_L6.6-W4.4` | 四路 1µH / 40mΩ / 1.4A Isat 电源滤波，分别由 `PWR_3V3_FB` 产生 SFP1/2 的 VCCR、VCCT |
| `C56`–`C61` | `C14663` / `C19702` | — | `C0603` | 每路 VCCR 为 10µF+100nF，VCCT 为 100nF；对应 SFP MSA 推荐的主机侧供电滤波 |

## 页9：HDMI / GPIO

| 位号 | 器件型号 | LCSC | 封装 | 状态 |
|---|---|---|---|---|
| `J10` | `HDMI高清座` | `C9900018290` | `HDMI-SMD_HDMI-19PIN-043` | 真实库对象；19/20 pins 已接入，14 脚为库明确 Reserved N.C.；TMDS/DDC/HPD 已与 U10 同网 |
| `U10` | `SII9134CTU` | `C369569` | `LQFP-100_L14.0-W14.0-P0.50-LS16.0-BL` | 真实 HDMI 深彩色发射器；24-bit RGB、I2C/DDC/HPD/TMDS 已接入；未用视频/音频输入按数据手册接 GND，pin 24 INT 输出显式 NC。CVCC18→`HDMI_CORE_1V8`；PVCC1 pin28→L12→`HDMI_PLL1_1V8`、PVCC2 pin42→L13→`HDMI_PLL2_1V8`；AVCC18 pins32/38→L11→`HDMI_AVCC_1V8`；AVCC33 pin44→L14→`HDMI_AVCC_3V3`；IOVCC33 pins14/53/66/89 保持 `PWR_3V3_FB`。HDMI 音频功能未实现 |
| `U11` | `TLV75518PDQNT` | `C2873590` | `X2SON-4_L1.0-W1.0-P0.65-TL-EP` | 真实 1.8 V/500 mA LDO；输入接 `VBUS_5V`、输出接 `HDMI_CORE_1V8`；C7=10µF、C8=100nF 对该轨去耦 |
| `L11` | `BLM18SG121TN1D` | `C113030` | `L0603` | `HDMI_CORE_1V8→HDMI_AVCC_1V8` 串联磁珠；120Ω@100MHz、3A |
| `C97`–`C100` | `C45783` / `C14663` / `C53547` | — | `C0805/C0603/C0402` | AVCC18 支路去耦：22µF、100nF、2×1nF C0G，均接 `HDMI_AVCC_1V8→GND`；C45=100nF 仍保留在 U10 页 |
| `L14` | `BLM18SG121TN1D` | `C113030` | `L0603` | `PWR_3V3_FB→HDMI_AVCC_3V3` 串联磁珠，为 U10.AVCC33 滤波 |
| `C107`–`C109` | `C45783` / `C14663` / `C53547` | — | `C0805/C0603/C0402` | AVCC33 后级去耦：22µF、100nF、1nF C0G，均接 `HDMI_AVCC_3V3→GND` |
| `J11`, `J12` | `FemaleHeader_1.27MM_2*30P_H4.3` | `C9900266424` | `CONN-SMD_FEMALEHEADER_1.27MM_2X30P_H4.3` | 两个真实 2×30 1.27 mm 连接器；各 60/60 pins 已接入 GPIO_A/GPIO_B 接口网络 |

| `R3` | `AC0603FR-07698RL` | `C144640` | `R0603` | 真实 698 Ω ±1% 电阻；SiI9134 `EXT_SWG` 到 `HDMI_AVCC_1V8`，依据数据手册要求 |
| `D2`, `D3`, `D4` | `TPD4E02B04QDQARQ1` | `C1973193` | `USON-10_L2.5-W1.0-P0.50-BL` | 真实 TI 四通道高速 ESD 阵列；D2 保护 `HDMI_TX2/1`，D3 保护 `HDMI_TX0` 与时钟，D4 保护 DDC/CEC/HPD；未用库脚明确 NC，两个 GND 脚逐脚接 `GND`；最终 HDMI 保护布局/回流仍需 PCB 阶段复核 |

## 页4：GTP 参考时钟

| 位号 | 器件型号 | LCSC | 封装 | 状态 |
|---|---|---|---|---|
| `X2` | — | — | — | 2026-10-14 已删除；官方网表中不存在实际位号 X2。原器件只产生无消费端的单端 `GTP_REFCLK_100M`，不进入当前 BOM。 |
| `R4` | `CR0603F100RP05Z` | `C881316` | `R0603` | 真实 100 Ω ±1% 参考电阻；一端接 `GTP_MGTRREF`，另一端接 `GTP_AVTT_1V2`，按 AMD UG482 接入 MGTAVTT；参考电阻与回流的 PCB 邻近关系仍待板级检查 |
| `C18` | `C14663` | `CC0603KRX7R9BB104`，YAGEO | `C0603` | `100nF`；GTP `AVCC_1V0→GND` 模拟电源去耦 |
| `C19` | `C14663` | `CC0603KRX7R9BB104`，YAGEO | `C0603` | `100nF`；GTP `AVTT_1V2→GND` 模拟电源去耦 |
| `C20` | `C14663` | `CC0603KRX7R9BB104`，YAGEO | `C0603` | `100nF`；`PWR_1V8→GND` 去耦（不是 GTP 的 VCCAUX 专用电源脚） |
| `C142` | `CL10A475KO8NNNC` | `C19666` | `C0603` | Samsung 4.7µF ±10%、16V、X5R；GTP `AVCC_1V0→GND`，与 C18/C143 组成 4.7µF+2×100nF 旁路组 |
| `C143` | `CC0603KRX7R9BB104` | `C14663` | `C0603` | YAGEO 100nF ±10%、50V、X7R；GTP `AVCC_1V0→GND`，为每组 GTP 电源补齐第二颗高频旁路 |
| `X4` | `511BBA125M000AAGR` | `C2014921` | `OSC-SMD_6P-L7.0-W5.0-BL` | 真实 3.3 V、125 MHz LVDS 差分振荡器；pin4/5=`SFP_REFCLK_P/N_SRC`，经 C86/C87 AC 耦合后到 GTP `SFP_REFCLK_P/N`；OE 由 `R21=4.7kΩ` 上拉，pin2 为显式 NC，电源由 `PWR_3V3_FB` 供给 |
| `R21` | `0603WAF4701T5E` | `C23162` | `R0603` | 真实 4.7 kΩ 上拉；`X4.OE` 到 `PWR_3V3_FB` |
| `C24` | `CC0603KRX7R9BB104` | `C14663` | `C0603` | 真实 100 nF 去耦；`X4.VDD` 到 `GND` |

## 记录规则

## 2026-10-13 当前工程库对象复核

通过官方原理图 API 对当前打开的 `03_Schematic/xc7z015_devboard_schematic.eprj2` 做实时回读：`83/1424`、`188/1741` 和 `269/1925` 均为历史快照；当前工程器件/管脚/DRC 状态以本文末尾的 2026-10-17 实时复核及 `verification_report_20261014.md` 第100节为准。

## 历史快照：2026-10-14 工程库对象复核

当前官方网表为 `188` 个唯一实际位号、`1741` 条管脚记录，其中 `1602` 个活动管脚、`139` 个显式 NC、活动空网 `0`。全部 188 个制造器件均有 supplier part、supplier、MPN、symbol、device 和 footprint 关联；`R71=C17168`、`U23=C9900000854` 为本轮真实立创库对象。`R36.1` 当前接 `PWR_1V8`，`X2` 已从当前工程和 BOM 删除。该段仅为历史快照，详细历史证据见 `02_Components/verification_report_20261014.md`。

## 2026-10-16 实时网表与器件状态（历史快照）

2026-10-16 P7 Ethernet 电源斜率与 J6 屏蔽网络修正后，`pin_to_net.csv` 为 `1925` 条逐脚记录、`1795` 个活动网络、`130` 个显式 NC、`269` 个唯一位号；活动空网、NC 误接、缺失网表管脚、重复记录均为 `0`。P7 原生引脚/导线/网口审计为 `208/208`，其中 `192` 活动脚、`16` 个 NC，活动空网与多网脚均为 `0`。全页来源回读为 `272` 个器件符号实例/`269` 个唯一位号（U1 的四个符号单元为同一多单元器件）；只有项目库机械接口 J7 没有供应商料号字段，其他器件均有 supplier part、symbol、device 与 footprint。CSV SHA-256：`78DC3CC51079F6836FAE4B4FE4B2010BCB77E40F30BD6ED2A3435DADEEFA26E9`。P1–P9 上次全页严格 DRC 均 `passed=true`，J6 修改后 P7 严格 DRC 再次通过；P7 零项 TXT：`C:/Users/Henry/Downloads/schDrcLog_2026-10-16_P7_ETH_SHIELD_zero.txt`。逐项依据见 `02_Components/verification_report_20261014.md` 第 98 节。

U24/TPS54320 的 EN 原先接 `POWER_EN`，而 `POWER_EN` 经零欧 R71 接到 TPS2121 的输出 `VBUS_5V`；该输出又可能依赖 U24 从 PCIe 12 V 生成的 `PCIE_5V`，形成启动依赖环。2026-10-16 已移除 U24.EN 专属导线与网口，并将 EN 标为显式 NC。TI TPS54320 数据手册说明 EN 内部上拉可使悬空 EN 默认使能；因此在 `PCIE_12V_PROTECTED` 存在时 U24 可先启动，USB 输入时 U25 仍选择 USB 电源。U24.EN 当前坐标保持 `(1810,320)`，网络空、NC 标记有效。其余稳压器仍由 `POWER_EN` 控制。

- 新器件必须先在 `立创商城` 或已验证的 EDA 库中选定，再直接放置。
- 记录 LCSC 编号、制造商编号、封装、来源页和验证状态；缺一项就保持 `Blocked`，不制作假符号。
- 设计位号可由 EDA 自动分配；器件型号、制造商、封装和供应商字段不通过属性编辑来替换器件。

## 2026-10-17 实时器件与管脚状态

当前全页逐脚表为 `2141` 条记录：`2000` 个活动脚、`141` 个原生 NC，活动空网、NC 误接、重复 pin 均为 `0`。`pin_to_net.csv` SHA-256：`A61E3123092123E3D7B92A83F3DA685FB3DEB6AE68BC521D1A4E68E94F68C878`。当前官方网表为446个网络块；360个 part 符号实例对应357个唯一位号。P1–P9最新严格 DRC 调用均返回`passed=false`；P6原生面板曾显示导线`$6N293`重复网名`SD_CARD_3V3/SD_CARD_3V3`。清空C151.2至同名电源标志导线上的显式net字段后，卡侧网表未变但聚合DRC仍有`warn:1`，当前条目是否相同待原生TXT复核。用户确认板级环境−20…+40°C；X6=`C1985574`工作温度−40…+125°C，U13/U17热筛查在40°C环境下低于125°C，但板级θJA、XPE代理负载及断电边界仍provisional。当前目标保持`active`。

## 2026-11-13 current source/PCB inductor cross-check
The older L2=4.7uH entry above is superseded for the current project, not an instruction to change the circuit. Cross-checked the 2026-11-08 native .epro2 schematic backup and current stage14 Backplane board:
- U16 (core): 470nH = 0.47uH, MHCI04012-R47M-R8, C329533.
- L2 (DDR): 2.2uH, MPIT6045-2R2M-LF, C696488.
No inductor value or part was changed by this audit. Use these verified values plus actual effective capacitance/ESR for stability and peak-current checks, not the historical register value. An earlier work-status message incorrectly called core U16 4.7uH; corrected promptly after source cross-check.
