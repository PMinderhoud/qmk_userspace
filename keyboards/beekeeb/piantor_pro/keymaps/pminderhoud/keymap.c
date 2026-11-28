// Copyright 2023 QMK
// SPDX-License-Identifier: GPL-2.0-or-later

#include "keycodes.h"
#include "keymap_us.h"
#include "quantum_keycodes.h"
#include "keymap.h"
#include "quantum.h"
#include QMK_KEYBOARD_H
#include "features/caps_word.h"

// Mappings
const uint32_t unicode_map[] PROGMEM = {
  [U_SS_LOWER]   = 0x00df,  // ß
  [U_SS_UPPER]   = 0x1e9e,  // ẞ
  [U_NTIL_LOWER] = 0x00f1,  // ñ
  [U_NTIL_UPPER] = 0x00d1,  // Ñ
  [U_CCED_LOWER] = 0x00e7,  // ç
  [U_CCED_UPPER] = 0x00c7,  // Ç
  [U_IQUE_SYM]   = 0x00bf,  // ¿
  [U_A_TREMA_L]  = 0x00e4,  // ä
  [U_A_TREMA_U]  = 0x00c4,  // Ä
  [U_A_AIGU_L]   = 0x00e1,  // á
  [U_A_AIGU_U]   = 0x00c1,  // Á
  [U_A_CIRC_L]   = 0x00e2,  // â
  [U_A_CIRC_U]   = 0x00c2,  // Â
  [U_A_GRAVE_L]  = 0x00e0,  // à
  [U_A_GRAVE_U]  = 0x00c0,  // À
  [U_E_TREMA_L]  = 0x00eb,  // ë
  [U_E_TREMA_U]  = 0x00cb,  // Ë
  [U_E_AIGU_L]   = 0x00e9,  // é
  [U_E_AIGU_U]   = 0x00c9,  // É
  [U_E_GRAVE_L]  = 0x00e8,  // è
  [U_E_GRAVE_U]  = 0x00c8,  // È
  [U_E_CIRC_L]   = 0x00ea,  // ê
  [U_E_CIRC_U]   = 0x00ca,  // Ê
  [U_I_TREMA_L]  = 0x00ef,  // ï
  [U_I_TREMA_U]  = 0x00cf,  // Ï
  [U_I_AIGU_L]   = 0x00ed,  // í
  [U_I_AIGU_U]   = 0x00cd,  // Í
  [U_I_CIRC_L]   = 0x00ee,  // î
  [U_I_CIRC_U]   = 0x00ce,  // Î
  [U_I_GRAVE_L]  = 0x00ec,  // ì
  [U_I_GRAVE_U]  = 0x00cc,  // Ì
  [U_O_TREMA_L]  = 0x00f6,  // ö
  [U_O_TREMA_U]  = 0x00d6,  // Ö
  [U_O_AIGU_L]   = 0x00f3,  // ó
  [U_O_AIGU_U]   = 0x00d3,  // Ó
  [U_O_CIRC_L]   = 0x00f4,  // ô
  [U_O_CIRC_U]   = 0x00d4,  // Ô
  [U_O_GRAVE_L]  = 0x00f2,  // ò
  [U_O_GRAVE_U]  = 0x00d2,  // Ò
  [U_U_TREMA_L]  = 0x00fc,  // ü
  [U_U_TREMA_U]  = 0x00dc,  // Ü
  [U_U_AIGU_L]   = 0x00fa,  // ú
  [U_U_AIGU_U]   = 0x00da,  // Ú
  [U_U_CIRC_L]   = 0x00fb,  // û
  [U_U_CIRC_U]   = 0x00db,  // Û
  [U_U_GRAVE_L]  = 0x00f9,  // ù
  [U_U_GRAVE_U]  = 0x00d9,  // Ù
  [U_EURO_]       = 0x20ac,  // €
};


// clang-format off
const uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {
// Lesswood layout - https://cyanophage.github.io/playground.html?layout=jyou%3Dxldpz*ciae-khtnsw%27%2C.%3B%2Fqmgfv%5Crb&mode=ergo&lan=dutch&thumb=r
// Modified variant of Enthium V13 layout for improved performance with dutch while keeping english typing efficient.
// Home row mods are: C=Ctrl, I=Alt, A=GUI, E=Shift, H=Ctrl, T=Alt, N=GUI, S=Shift

        [LESSWOOD] = LAYOUT_split_3x6_3(
  //,-----------------------------------------------------.                    ,-----------------------------------------------------.
     KC_ESC,      KC_F,TD(TD_Y),    KC_O,    KC_U,KC_EQUAL,                          KC_Z,    KC_L,    KC_D,    KC_P,    KC_V, TM_MUTE,
  //|--------+--------+--------+--------+--------+--------|                    |--------+--------+--------+--------+--------+--------|
      KC_SLSH,LWHOME_C,LWHOME_I,LWHOME_A,LWHOME_E, KC_MINS,                         KC_K,LWHOME_H,LWHOME_T,LWHOME_N,LWHOME_S,    KC_X,
  //|--------+--------+--------+--------+--------+--------|                    |--------+--------+--------+--------+--------+--------|
      KC_BSLS, KC_QUOT,KC_COMMA,    KC_J, KC_DOT, KC_SCLN,                       TD(TD_Q),    KC_M,    KC_G,    KC_B,    KC_W,KC_ENTER,
  //|--------+--------+--------+--------+--------+--------+--------|  |--------+--------+--------+--------+--------+--------+--------|
                                         L_EN_VST,L_SP_NAV,L_TB_DIA,   L_BS_VST, L_R_SYM,L_REP_FNC
                                      //`--------------------------'  `--------------------------'

  ),

      [DIACRIT] = LAYOUT_split_3x6_3(
  //,-----------------------------------------------------.                    ,-----------------------------------------------------.
        QK_LLCK, _______,PK_SMSAD,PK_SMHAP,  U_EURO, _______,                      U_UGRAV, U_OGRAV, U_EGRAV, U_AGRAV, U_IGRAV, _______,
  //|--------+--------+--------+--------+--------+--------|                    |--------+--------+--------+--------+--------+--------|
      _______,    U_SS,  U_NTIL,  U_CCED, KC_LSFT, _______,                      U_UTREM, U_OTREM, U_ETREM, U_ATREM, U_ITREM, _______,
  //|--------+--------+--------+--------+--------+--------|                    |--------+--------+--------+--------+--------+--------|
      _______, _______, _______, _______, _______, _______,                      U_UAIGU, U_OAIGU, U_EAIGU, U_AAIGU, U_IAIGU, _______,
  //|--------+--------+--------+--------+--------+--------+--------|  |--------+--------+--------+--------+--------+--------+--------|
                                          _______, _______, _______,    _______, _______, _______
                                      //`--------------------------'  `--------------------------'

  ),

    [SYM] = LAYOUT_split_3x6_3(
  //,-----------------------------------------------------.                    ,-----------------------------------------------------.
        QK_LLCK, KC_PERC, KC_PLUS, KC_MINS,  KC_DLR, KC_LCBR,                      KC_RCBR,    KC_7,    KC_8,    KC_9,   KC_AT, KC_COLN,
  //|--------+--------+--------+--------+--------+--------|                    |--------+--------+--------+--------+--------+--------|
      KC_GRAVE, KC_EXLM, KC_LABK, KC_RABK,SHOME_EQ, KC_LPRN,                      KC_RPRN,    KC_1,    KC_2,    KC_3,    KC_0, KC_QUES,
  //|--------+--------+--------+--------+--------+--------|                    |--------+--------+--------+--------+--------+--------|
      KC_TILD, KC_CIRC, KC_ASTR, KC_SLSH, KC_UNDS, KC_LBRC,                      KC_RBRC,    KC_4,    KC_5,    KC_6,  KC_DOT, _______,
  //|--------+--------+--------+--------+--------+--------+--------|  |--------+--------+--------+--------+--------+--------+--------|
                                          KC_AMPR, _______, KC_PIPE,    _______, _______, _______
                                      //`--------------------------'  `--------------------------'
  ),

    [NAV] = LAYOUT_split_3x6_3(
  //,-----------------------------------------------------.                    ,---------------------------------------------------------------.
        QK_LLCK,SK_PRDSK,SK_NWDSK,SK_CLDSK,SK_NXDSK, SELWORD,                    G(KC_TAB),C(KC_LEFT), S(KC_F10),    KC_F11,C(KC_RGHT),  KC_F12,        // Goto definition, combine with ctrl to go to implementations, also works as fullscreen
  //|--------+--------+--------+--------+--------+--------|                    |--------+----------+----------+----------+----------+----------|
      KC_PSCR, KC_LGUI, KC_LALT, KC_LCTL, KC_LSFT, C(KC_A),                      KC_PSCR,   KC_LEFT,   KC_DOWN,     KC_UP,   KC_RGHT,  KC_F8,         // nav to next error in errorlist (and other toolwindows in VS)
  //|--------+--------+--------+--------+--------+--------|                    |--------+----------+----------+----------+----------+----------|
      C(KC_Y), C(KC_Z), C(KC_X), C(KC_C), C(KC_V), G(KC_V),                      KC_WSCH,   KC_HOME,   KC_PGDN,   KC_PGUP,    KC_END,S(C(KC_BSLS)),   // nav to start/end of selected bracket
  //|--------+--------+--------+--------+--------+--------+--------|  |--------+--------+----------+----------+----------+----------+----------|
                                          _______, _______, _______,    KC_ENTER, _______, L_DL_FNC
                                      //`--------------------------'  `--------------------------'
  ),

    [FUNC] = LAYOUT_split_3x6_3(
  //,-----------------------------------------------------.                    ,-----------------------------------------------------.
        QK_LLCK,CONSTCSE,CAMELCSE,PASCLCSE,CAPSWORD, KC_CAPS,                      DM_RSTP,   KC_F9,  KC_F10,  KC_F11,  KC_F12, MO(ADJUST),
  //|--------+--------+--------+--------+--------+--------|                    |--------+--------+--------+--------+--------+--------|
      XXXXXXX, KC_LGUI, KC_LALT, KC_LCTL, KC_LSFT, DM_PLY1,                      DM_REC1,   KC_F5,   KC_F6,   KC_F7,   KC_F8, XXXXXXX,
  //|--------+--------+--------+--------+--------+--------|                    |--------+--------+--------+--------+--------+--------|
      XXXXXXX, G(C(A(KC_2))), G(C(A(KC_3))), G(C(A(KC_4))), G(S(KC_TILD)), DM_PLY2,                      DM_REC2,   KC_F1,   KC_F2,   KC_F3,   KC_F4, XXXXXXX,
  //|--------+--------+--------+--------+--------+--------+--------|  |--------+--------+--------+--------+--------+--------+--------|
                                       MO(ADJUST), _______, _______,    _______, _______, _______
                                      //`--------------------------'  `--------------------------'
  ),

    [ADJUST] = LAYOUT_split_3x6_3(
  //,-----------------------------------------------------.                         ,-----------------------------------------------------.
      QK_BOOT, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,                           XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,
  //|--------+--------+--------+--------+--------+--------|                         |--------+--------+--------+--------+--------+--------|
      XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,                     XXXXXXX, XXXXXXX, XXXXXXX, DF(LESSWOOD), DF(GAME), XXXXXXX,
  //|--------+--------+--------+--------+--------+--------|                         |--------+--------+--------+--------+--------+--------|
      XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,                           XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,
  //|--------+--------+--------+--------+--------+--------+--------|                |--------+--------+--------+--------+--------+--------+--------|
                                          XXXXXXX, XXXXXXX, XXXXXXX,                  XXXXXXX, XXXXXXX, XXXXXXX
                                      //`--------------------------'                `--------------------------'
  ),

  [VSTUDIO] = LAYOUT_split_3x6_3(
  //,-----------------------------------------------------------.                      ,-----------------------------------------------------------.
         QK_LLCK,VS_FORMAT,VS_PRERRS, VS_BRKPT, VS_DEBUG,VS_STPDBG,                         XXXXXXX,VS_GOFILE, VS_GODEF, VS_PKDEF,  XXXXXXX,  XXXXXXX,
  //|---------+---------+---------+---------+---------+---------|                      |---------+---------+---------+---------+---------+---------|
       XXXXXXX,VS_SEARCH,VS_NXERRS,VS_STINTO,VS_STOVER, VS_STOUT,                        VS_GOALL,VS_COMMND,VS_GOIMPL,VS_SHOWPARAM,  XXXXXXX,  XXXXXXX,
  //|---------+---------+---------+---------+---------+---------|                      |---------+---------+---------+---------+---------+---------|
       XXXXXXX,  XXXXXXX,  XXXXXXX,  XXXXXXX,  XXXXXXX,  XXXXXXX,                         XXXXXXX,VS_GOLINE, VS_GOREF,  XXXXXXX,  XXXXXXX,  XXXXXXX,
  //|---------+---------+---------+---------+---------+---------+---------|  |---------+---------+---------+---------+---------+---------+---------|
                                               VS_QACT,VS_ISENSE,VS_COPILOT,     VS_QACT,VS_ISENSE,VS_COPILOT
                                          //`-----------------------------'  `-----------------------------'
  ),

    [MOUSE] = LAYOUT_split_3x6_3(
  //,-----------------------------------------------------.                         ,-----------------------------------------------------.
      QK_LLCK, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,                            OM_W_U, OM_BTNS, OM_U   , OM_DBLS, OM_FAST, XXXXXXX,
  //|--------+--------+--------+--------+--------+--------|                         |--------+--------+--------+--------+--------+--------|
      XXXXXXX, KC_LGUI, KC_LALT, KC_LCTL, KC_LSFT, XXXXXXX,                           OM_W_D , OM_L   , OM_D   , OM_R   , OM_SLOW, XXXXXXX,
  //|--------+--------+--------+--------+--------+--------|                         |--------+--------+--------+--------+--------+--------|
      XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,                           OM_RELS, OM_HLDS, OM_SEL1, OM_SEL2, OM_SEL3, XXXXXXX,
  //|--------+--------+--------+--------+--------+--------+--------|                |--------+--------+--------+--------+--------+--------+--------|
                                          XXXXXXX, XXXXXXX, XXXXXXX,                  XXXXXXX, XXXXXXX, XXXXXXX
                                      //`--------------------------'                `--------------------------'
  ),

// Game layer: alpha rows shifted 1 column right for column-stagger ergonomics.
// Physical ESDF positions output standard WASD. Numbers row stays unshifted.
// Left thumb: Ctrl, Space, G (grenade/utility). Right side: passthrough for mouse use.
    [GAME] = LAYOUT_split_3x6_3(
  //,-----------------------------------------------------.                         ,-----------------------------------------------------.
      KC_ESC,     KC_1,    KC_2,    KC_3,    KC_4,    KC_5,                           KC_6,    KC_7,    KC_8,    KC_9,    KC_0, DF(LESSWOOD),
  //|--------+--------+--------+--------+--------+--------|                         |--------+--------+--------+--------+--------+--------|
      KC_GRV,   KC_TAB,    KC_Q,    KC_W,    KC_E,    KC_R,                           KC_Y,    KC_U,    KC_I,    KC_O,    KC_P, KC_BSPC,
  //|--------+--------+--------+--------+--------+--------|                         |--------+--------+--------+--------+--------+--------|
      KC_LCTL, KC_LSFT,    KC_A,    KC_S,    KC_D,    KC_F,                           KC_H,    KC_J,    KC_K,    KC_L, KC_SCLN, KC_ENT,
  //|--------+--------+--------+--------+--------+--------+--------|                |--------+--------+--------+--------+--------+--------+--------|
                                          KC_LALT, KC_SPC,     KC_G,                  KC_T,    KC_B, KC_RSFT
                                      //`--------------------------'                `--------------------------'
  ),
};
// clang-format on

enum combos {
  ACIRC,
  ECIRC,
  ICIRC,
  OCIRC,
  UCIRC,
    EXCLAMATION_LW,
    COLON_LW,
    DBL_QTE_LW,
    QUESTION_LW,
  GRAVE,
  ISNOT,
  DOT_SYM,
  DBL_QTE_SYM,
  ZEROX,
  DBLZERO,
  TRPLZERO,
  LAMBDA,
  LAMBDABLK,
  CAPSWORDCS,
  HASH,
  CAPSWORDCLW,
  JO,
  JOU,
  ESC_LW,
};

const uint16_t PROGMEM acirc_combo[] = {U_ATREM, U_AAIGU, COMBO_END};
const uint16_t PROGMEM ecirc_combo[] = {U_ETREM, U_EAIGU, COMBO_END};
const uint16_t PROGMEM icirc_combo[] = {U_ITREM, U_IAIGU, COMBO_END};
const uint16_t PROGMEM ocirc_combo[] = {U_OTREM, U_OAIGU, COMBO_END};
const uint16_t PROGMEM ucirc_combo[] = {U_UTREM, U_UAIGU,  COMBO_END};
const uint16_t PROGMEM exclamation_lw_combo[] = {KC_G, KC_M, COMBO_END};
const uint16_t PROGMEM colon_lw_combo[]   = {KC_COMMA, KC_J,    COMBO_END};
const uint16_t PROGMEM dblqte_lw_combo[] = {KC_G, KC_B, COMBO_END};
const uint16_t PROGMEM question_lw_combo[] = {KC_J,     KC_DOT,  COMBO_END};
const uint16_t PROGMEM grave_combo[] = {KC_QUOT,KC_COMMA, COMBO_END};
const uint16_t PROGMEM notnull_combo[] = {KC_EXLM, SHOME_EQ, COMBO_END};
const uint16_t PROGMEM dotsym_combo[] = {KC_6, KC_DOT, COMBO_END};
const uint16_t PROGMEM dblqtesym_combo[] = {KC_5, KC_6, COMBO_END};
const uint16_t PROGMEM zerox_combo[] = {KC_1, KC_2, COMBO_END};
const uint16_t PROGMEM doublezero_combo[] = {KC_3, KC_0, COMBO_END};
const uint16_t PROGMEM triplezero_combo[] = {KC_2, KC_3, KC_0, COMBO_END};
const uint16_t PROGMEM lambda_combo[] = {SHOME_EQ,KC_RABK, COMBO_END};             // = >
const uint16_t PROGMEM lambdablk_combo[] = {SHOME_EQ,KC_RABK,KC_LABK, COMBO_END};  // = > <
const uint16_t PROGMEM capswdlw_combo[] = {LWHOME_E,LWHOME_H, COMBO_END};
const uint16_t PROGMEM hash_combo[] = {SHOME_EQ,KC_DLR, COMBO_END};
const uint16_t PROGMEM jo_lw_combo[]    = {TD(TD_Y), KC_O,            COMBO_END};
const uint16_t PROGMEM jou_lw_combo[]   = {TD(TD_Y), KC_O,    KC_U,    COMBO_END};
const uint16_t PROGMEM esc_lw_combo[]   = {L_EN_VST, L_SP_NAV,           COMBO_END};

combo_t key_combos[] = {
  [ACIRC] = COMBO(acirc_combo, U_ACIRC),
  [ECIRC] = COMBO(ecirc_combo, U_ECIRC),
  [ICIRC] = COMBO(icirc_combo, U_ICIRC),
  [OCIRC] = COMBO(ocirc_combo, U_OCIRC),
  [UCIRC] = COMBO(ucirc_combo, U_UCIRC),
    [EXCLAMATION_LW] = COMBO(exclamation_lw_combo, KC_EXCLAIM),
    [COLON_LW] = COMBO(colon_lw_combo, KC_COLON),
  [DBL_QTE_LW] = COMBO(dblqte_lw_combo, KC_DOUBLE_QUOTE),
  [QUESTION_LW] = COMBO(question_lw_combo, KC_QUESTION),
  [GRAVE] = COMBO(grave_combo, KC_GRAVE),
  [ISNOT] = COMBO(notnull_combo, PK_ISNOT),
  [DOT_SYM] = COMBO(dotsym_combo, KC_COMMA),
  [DBL_QTE_SYM] = COMBO(dblqtesym_combo, KC_DOUBLE_QUOTE),
  [ZEROX] = COMBO(zerox_combo, PK_ZEROX),
  [DBLZERO] = COMBO(doublezero_combo, PK_DZERO),
  [TRPLZERO] = COMBO(triplezero_combo, PK_TZERO),
  [LAMBDA] = COMBO(lambda_combo,PK_LAMBDA),
  [LAMBDABLK] = COMBO(lambdablk_combo,PK_LAMBDABLK),
  [HASH] = COMBO(hash_combo, PK_HASH),
  [CAPSWORDCLW] = COMBO(capswdlw_combo,CAPSWORD),
  [JO]           = COMBO(jo_lw_combo,  PK_JO),
  [JOU]          = COMBO(jou_lw_combo, PK_JOU),
  [ESC_LW]       = COMBO(esc_lw_combo, KC_ESC),
};

// Where each combo works. A combo not listed here works on any layer where its keys exist.
// GAME turns all combos off so number and letter presses stay plain keys.
bool combo_should_trigger(uint16_t combo_index, combo_t *combo, uint16_t keycode, keyrecord_t *record) {
  if (layer_state_is(GAME)) {
    return false;
  }
  switch (combo_index) {
    case EXCLAMATION_LW:
    case COLON_LW:
    case DBL_QTE_LW:
    case QUESTION_LW:
    case GRAVE:
    case CAPSWORDCLW:
    case ESC_LW:
    case JO:
    case JOU:
      return layer_state_is(LESSWOOD);
    case DOT_SYM:
    case DBL_QTE_SYM:
    case ZEROX:
    case DBLZERO:
    case TRPLZERO:
    case ISNOT:
    case LAMBDA:
    case LAMBDABLK:
    case HASH:
      return layer_state_is(SYM);
  }
  return true;
}


bool remember_last_key_user(uint16_t keycode, keyrecord_t* record,
                                                        uint8_t* remembered_mods) {
        if (keycode == PK_REP_FNC) {
                return false;
        }
        return true;
}

static uint16_t repeat_func_timer;
static bool repeat_func_was_on;

bool process_record_user(uint16_t keycode, keyrecord_t* record) {
  // Your macros ...
  switch (keycode) {
    case PK_REP_FNC:
        if (record->event.pressed) {
            repeat_func_timer = timer_read();
            repeat_func_was_on = layer_state_is(FUNC);
            layer_on(FUNC);
        } else {
            if (!repeat_func_was_on) {
                layer_off(FUNC);
            }
            if (timer_elapsed(repeat_func_timer) < TAPPING_TERM) {
                keyevent_t repeat_event = record->event;
                repeat_event.pressed = true;
                repeat_key_invoke(&repeat_event);
                repeat_event.pressed = false;
                repeat_key_invoke(&repeat_event);
            }
        }
        return false;
    case PK_HASH:
        if (record->event.pressed) {
            SEND_STRING("#");
        }
        break;
    case PK_JO:
        if (record->event.pressed) {
            uint8_t mods = get_mods() | get_oneshot_mods();
            if (mods & MOD_MASK_SHIFT) {
                clear_mods();
                clear_oneshot_mods();
                SEND_STRING("Jo");
                set_mods(mods);
            } else {
                SEND_STRING("jo");
            }
        }
        break;
    case PK_JOU:
        if (record->event.pressed) {
            uint8_t mods = get_mods() | get_oneshot_mods();
            if (mods & MOD_MASK_SHIFT) {
                clear_mods();
                clear_oneshot_mods();
                SEND_STRING("Jou");
                set_mods(mods);
            } else {
                SEND_STRING("jou");
            }
        }
        break;
    case PK_WIJ:
        if (record->event.pressed) {
            uint8_t mods = get_mods() | get_oneshot_mods();
            if (mods & MOD_MASK_SHIFT) {
                clear_mods();
                clear_oneshot_mods();
                SEND_STRING("Wij");
                set_mods(mods);
            } else {
                SEND_STRING("wij");
            }
        }
        break;
    case PK_SMHAP:
        if (record->event.pressed) {
            SEND_STRING(":-)");
        }
        break;
    case PK_SMSAD:
        if (record->event.pressed) {
            SEND_STRING(":-(");
        }
        break;
    case PK_ISNOT:
        if (record->event.pressed) {
            SEND_STRING(" is not ");
        }
        break;
    case PK_DZERO:
        if (record->event.pressed) {
            SEND_STRING("00");
        }
        break;
    case PK_TZERO:
        if (record->event.pressed) {
            SEND_STRING("000");
        }
        break;
    case PK_ZEROX:
        if (record->event.pressed) {
            SEND_STRING("0x");
        }
        break;
    case PK_LAMBDA:
        if (record->event.pressed) {
            SEND_STRING(" => ");
        }
        break;
    case PK_LAMBDABLK:
        if (record->event.pressed) {
            SEND_STRING(" => {\n");
        }
        break;
    case CAPSWORD:
        if (record->event.pressed) {
            toggle_caps_word_mode(CAPS_WORD_MODE_DEFAULT);
            return false;
        }
        break;
    case CAMELCSE:
        if (record->event.pressed) {
            toggle_caps_word_mode(CWMODE_CAMEL_CASE);
            return false;
        }
        break;
    case PASCLCSE:
        if (record->event.pressed) {
            toggle_caps_word_mode(CWMODE_PASCAL_CASE);
            return false;
        }
        break;
    case CONSTCSE:
        if (record->event.pressed) {
            toggle_caps_word_mode(CWMODE_CONSTANT_CASE);
            return false;
        }
        break;
  }

  return true;
}

// LESSWOOD is the layer the keyboard starts on.
void keyboard_post_init_user(void) {
  default_layer_set(1UL << LESSWOOD);
}

// Chordal hold configuration
const char chordal_hold_layout[MATRIX_ROWS][MATRIX_COLS] PROGMEM =
    LAYOUT_split_3x6_3(
        'L', 'L', 'L', 'L', 'L', 'L',  'R', 'R', 'R', 'R', 'R', 'R',
        'L', 'L', 'L', 'L', 'L', 'L',  'R', 'R', 'R', 'R', 'R', 'R',
        'L', 'L', 'L', 'L', 'L', 'L',  'R', 'R', 'R', 'R', 'R', 'R',
                       '*', '*', '*',  '*', '*', '*'
    );

bool get_chordal_hold(uint16_t tap_hold_keycode,
                     keyrecord_t* tap_hold_record,
                     uint16_t other_keycode,
                     keyrecord_t* other_record) {
  // Allow some one hand combinations
  switch (tap_hold_keycode) {
    case HOME_I:  // I + L (GUI+L - lock computer).
      if (other_keycode == KC_L) { return true; }
      break;
  }
  // Otherwise, follow the opposite hands rule.
  return get_chordal_hold_default(tap_hold_record, other_record);
}

// Tap dance function
void dance_q_finished(tap_dance_state_t *state, void *user_data) {
    uint8_t mods      = get_mods();
    uint8_t weak_mods = get_weak_mods();
    uint8_t osm       = get_oneshot_mods();
    bool shift_active = ((mods | weak_mods | osm) & MOD_MASK_SHIFT) != 0;

    if (state->count == 1) {
        if (shift_active) {
            del_mods(MOD_MASK_SHIFT);
            del_weak_mods(MOD_MASK_SHIFT);
            clear_oneshot_mods();
            send_keyboard_report();
            tap_code16(S(KC_Q));
            tap_code(KC_U);
            set_mods(mods);
            set_weak_mods(weak_mods);
            set_oneshot_mods(osm);
            send_keyboard_report();
        } else {
            tap_code(KC_Q);
            tap_code(KC_U);
        }
    } else if (state->count == 2) {
        tap_code(KC_Q);
    } else {
        if (shift_active) {
            del_mods(MOD_MASK_SHIFT);
            del_weak_mods(MOD_MASK_SHIFT);
            clear_oneshot_mods();
            send_keyboard_report();
            tap_code16(S(KC_Q));
            tap_code(KC_U);
            tap_code(KC_E);
            set_mods(mods);
            set_weak_mods(weak_mods);
            set_oneshot_mods(osm);
            send_keyboard_report();
        } else {
            tap_code(KC_Q);
            tap_code(KC_U);
            tap_code(KC_E);
        }
    }
}

void dance_y_finished(tap_dance_state_t *state, void *user_data) {
    if (state->count == 1) {
        tap_code(KC_Y);
    } else {
        tap_code(KC_I);
        tap_code(KC_J);
    }
}

// Tap dance action
tap_dance_action_t tap_dance_actions[] = {
    [TD_Q] = ACTION_TAP_DANCE_FN(dance_q_finished),
    [TD_Y] = ACTION_TAP_DANCE_FN(dance_y_finished),
};
