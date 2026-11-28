// Copyright 2023 QMK
// SPDX-License-Identifier: GPL-2.0-or-later

#pragma once

#define RP2040_BOOTLOADER_DOUBLE_TAP_RESET
#define RP2040_BOOTLOADER_DOUBLE_TAP_RESET_TIMEOUT 1000U

#define SERIAL_USART_FULL_DUPLEX
#define SERIAL_USART_TX_PIN GP0
#define SERIAL_USART_RX_PIN GP1
#define SERIAL_USART_PIN_SWAP

#define USB_VBUS_PIN GP19

#define SPLIT_HAND_PIN GP17
#define SPLIT_HAND_PIN_LOW_IS_LEFT

#define UNICODE_SELECTED_MODES UNICODE_MODE_WINCOMPOSE

#define NO_AUTO_SHIFT_ALPHA

#define CHORDAL_HOLD

// Lets combo_should_trigger() decide per combo (used for the LESSWOOD Esc combo).
#define COMBO_SHOULD_TRIGGER

// Tap-hold configuration for home row mods.
#define TAPPING_TERM 200
#define PERMISSIVE_HOLD
