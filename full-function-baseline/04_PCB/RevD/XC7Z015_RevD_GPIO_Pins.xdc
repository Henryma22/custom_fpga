# Rev D GPIO package-pin assignments from the saved board.
# J11: GPIO_A_01 through GPIO_A_48. J12: GPIO_B_01 through GPIO_B_48.
# Apply interface electrical and timing constraints in the consuming design.

set revd_gpio_package_pin_map {
    GPIO_A_01 AA11
    GPIO_A_02 AB11
    GPIO_A_03 AA12
    GPIO_A_04 AB12
    GPIO_A_05 Y12
    GPIO_A_06 Y13
    GPIO_A_07 V18
    GPIO_A_08 W18
    GPIO_A_09 U11
    GPIO_A_10 U12
    GPIO_A_11 AB13
    GPIO_A_12 AB14
    GPIO_A_13 W12
    GPIO_A_14 W13
    GPIO_A_15 V13
    GPIO_A_16 V14
    GPIO_A_17 U13
    GPIO_A_18 U14
    GPIO_A_19 AA14
    GPIO_A_20 AA15
    GPIO_A_21 Y14
    GPIO_A_22 Y15
    GPIO_A_23 V15
    GPIO_A_24 W15
    GPIO_A_25 V16
    GPIO_A_26 W16
    GPIO_A_27 AB16
    GPIO_A_28 AB17
    GPIO_A_29 AA16
    GPIO_A_30 AA17
    GPIO_A_31 U19
    GPIO_A_32 V19
    GPIO_A_33 R17
    GPIO_A_34 T17
    GPIO_A_35 U17
    GPIO_A_36 U18
    GPIO_A_37 V11
    GPIO_A_38 W11
    GPIO_A_39 AB18
    GPIO_A_40 AB19
    GPIO_A_41 Y18
    GPIO_A_42 Y19
    GPIO_A_43 W17
    GPIO_A_44 Y17
    GPIO_A_45 AA19
    GPIO_A_46 AA20
    GPIO_A_47 AB21
    GPIO_A_48 AB22
    GPIO_B_01 H1
    GPIO_B_02 G1
    GPIO_B_03 A7
    GPIO_B_04 J1
    GPIO_B_05 J3
    GPIO_B_06 K2
    GPIO_B_07 J7
    GPIO_B_08 J6
    GPIO_B_09 B4
    GPIO_B_10 B3
    GPIO_B_11 C6
    GPIO_B_12 C5
    GPIO_B_13 D5
    GPIO_B_14 C4
    GPIO_B_15 D3
    GPIO_B_16 A5
    GPIO_B_17 K4
    GPIO_B_18 K3
    GPIO_B_19 L2
    GPIO_B_20 L1
    GPIO_B_21 L5
    GPIO_B_22 L4
    GPIO_B_23 M4
    GPIO_B_24 M3
    GPIO_B_25 M2
    GPIO_B_26 M1
    GPIO_B_27 P1
    GPIO_B_28 N3
    GPIO_B_29 N4
    GPIO_B_30 N1
    GPIO_B_31 P3
    GPIO_B_32 P2
    GPIO_B_33 N6
    GPIO_B_34 N5
    GPIO_B_35 J8
    GPIO_B_36 K8
    GPIO_B_37 R3
    GPIO_B_38 R2
    GPIO_B_39 R5
    GPIO_B_40 R4
    GPIO_B_41 P6
    GPIO_B_42 P5
    GPIO_B_43 T2
    GPIO_B_44 T1
    GPIO_B_45 P7
    GPIO_B_46 R7
    GPIO_B_47 U2
    GPIO_B_48 U1
}

foreach {gpio port_pin} $revd_gpio_package_pin_map {
    set_property PACKAGE_PIN $port_pin [get_ports $gpio]
}
