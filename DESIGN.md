---
name: I'm fine
description: 壁のスイッチのように、押せば切り替わり、今の状態が一目で分かる常駐ツール
colors:
  switch-on: "#2E7D32"
  switch-off: "#6B7280"
  switch-off-dark: "#5A5F66"
  on-text-dark: "#43A047"
  knob: "#FFFFFF"
  bg: "#F3F3F3"
  surface: "#FFFFFF"
  text: "#1B1B1B"
  muted: "#5C5C5C"
  border: "#E0E0E0"
  button-bg: "#E6E6E6"
  button-hover: "#D9D9D9"
  button-border: "#8A8A8A"
  disabled: "#9E9E9E"
  warn-bg: "#FDE7E9"
  bg-dark: "#202020"
  surface-dark: "#2B2B2B"
  text-dark: "#F2F2F2"
  muted-dark: "#A6A6A6"
  border-dark: "#3A3A3A"
  button-bg-dark: "#3A3A3A"
  button-hover-dark: "#474747"
  button-border-dark: "#767676"
  disabled-dark: "#6E6E6E"
  warn-bg-dark: "#5C2626"
typography:
  status:
    fontFamily: "Yu Gothic UI, Meiryo UI"
    fontSize: "12pt"
    fontWeight: 700
  body:
    fontFamily: "Yu Gothic UI, Meiryo UI"
    fontSize: "10pt"
    fontWeight: 400
  heading:
    fontFamily: "Yu Gothic UI, Meiryo UI"
    fontSize: "9pt"
    fontWeight: 700
  small:
    fontFamily: "Yu Gothic UI, Meiryo UI"
    fontSize: "9pt"
    fontWeight: 400
  switch-label:
    fontFamily: "Segoe UI, Arial"
    fontSize: "18px"
    fontWeight: 700
rounded:
  check: "5px"
  field: "12px"
  card: "12px"
  pill: "999px"
  switch: "32px"
spacing:
  hair: "2px"
  xs: "4px"
  sm: "8px"
  md: "12px"
  lg: "16px"
components:
  switch-on:
    backgroundColor: "{colors.switch-on}"
    textColor: "{colors.knob}"
    typography: "{typography.switch-label}"
    rounded: "{rounded.switch}"
    width: "200px"
    height: "64px"
  switch-off:
    backgroundColor: "{colors.switch-off}"
  button:
    backgroundColor: "{colors.button-bg}"
    textColor: "{colors.text}"
    typography: "{typography.small}"
    rounded: "{rounded.pill}"
    padding: "5px 14px"
  button-hover:
    backgroundColor: "{colors.button-hover}"
  card:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.card}"
    padding: "10px 12px"
---

# Design System: I'm fine

## Overview

**Creative North Star: "壁のスイッチ"**

部屋の壁のスイッチのように、押せば切り替わり、どちらになっているかが離れて見ても分かる。
画面の主役は大きなスイッチ1つで、ほかの要素はその下に静かに並ぶ。説明を読まなくても
使えることを優先する。派手な装飾と、色を増やすことはしない。

**Key Characteristics:**

- 大きなスイッチが最上部にある
- スイッチに合わせて、部品の角を丸くする
- 色は無彩色と、ON を表す緑だけ
- まとまりは面の色と 1px の枠線で区切る
- ライトとダークの2つの配色
- 状態は色に加えて、文字と形でも示す

## Colors

無彩色の画面に、ON の緑を1色だけ置く。`-dark` の付く名前はダーク用の値。

### Primary

- **ON の緑** (`switch-on`): ON のスイッチの地、ON の状態の文字 (ダークの文字は `on-text-dark`)。

### Neutral

- **OFF の灰** (`switch-off`): OFF のスイッチの地。
- **背景と面** (`bg` / `surface`): ウィンドウの地と、まとまりを載せる面。
- **本文と補助** (`text` / `muted`): 本文と、補足・見出し・版番号。
- **線** (`border` / `button-border`): カードの枠と、ボタンの枠 (背景と 3:1 以上)。

### 注意

- **入力の注意** (`warn-bg`): 正しくない値が入っている欄の地だけに使う。

### Named Rules

**緑は ON だけ。** 緑は「ON である」ことを意味する。ボタンや飾りには使わない。

## Typography

**Font:** Yu Gothic UI (無ければ Meiryo UI)。スイッチの中の英字は Segoe UI の太字。

### Hierarchy

- **Status** (700, 12pt): スイッチ下の経過時間と操作の案内。
- **Body** (400, 10pt): チェックボックス、入力欄、ラジオボタン。
- **Heading** (700, 9pt, muted): 設定ウィンドウの見出し。
- **Small** (400, 9pt): 補足、版番号、ボタン。

## Layout

- メイン画面は幅 300px (96 DPI)、外側の余白 16px。上からスイッチ、状態、停止時刻の
  カード、版番号と設定ボタン。
- 設定ウィンドウは1列。説明文の下に、見出しとカードの組を並べる。
- 余白は 2 / 4 / 8 / 12 / 16px。寸法は表示倍率に合わせて拡大する。
- ウィンドウの大きさは固定。

## Elevation & Depth

今の画面は平らで、影はスイッチのつまみだけにある (下に 2px、黒 60/255)。まとまりは
面の色と 1px の枠線で区切る。

今後は少し立体的にしてよい。足す場合はカードやボタンに薄い影を1段までとし、光るような
効果は使わない。tkinter の部品は影を持てないため、足すには画像で描く必要がある。

## Shapes

スイッチの丸みを全体の基準にし、角ばった形を使わない。ボタンは丸端 (スイッチと同じ形)、
カードと入力欄は半径 12px、チェックボックスは角丸の四角、ラジオボタンは円。
区切り線と 1px の枠線は使ってよい。

## Components

### スイッチ (このアプリの主役)

200×64px の丸端。ON は緑でつまみが右、OFF は灰でつまみが左。反対側に「ON」「OFF」を
白字で出す。切り替えはなめらかに動く。キーボードで選ぶと外側に枠が出て、Space か Enter で
切り替わる。

### ボタン

丸端で、灰の地に 1px の枠。内側の余白は縦 5px、横 14px。ホバーで地が一段濃くなり、
キーボードで選ぶと枠が濃い色の 2px になる。押せないときは文字が薄くなる。

### カード

面の色に 1px の枠、半径 12px。内側の余白は 10px 12px (設定ウィンドウは 8px 12px)。

### 入力欄

半径 12px の枠に、数値と上下の山形の矢印を並べる。選んでいる間は枠が緑になる。
正しくない値のときは地が `warn-bg` になる。矢印は長押しで繰り返し、ホイールと
上下キーでも増減する。

### チェックボックス・ラジオボタン

角丸の四角と円。入っている状態は本文の色で塗る (緑は使わない)。キーボードで選ぶと
外側に輪が出る。

### アイコン

ON は緑の丸に白いチェック、OFF は灰の丸に白い一時停止。トレイ、ウィンドウ、タスクバーで
同じ約束にする。

## Do's and Don'ts

### Do:

- **Do** 緑は ON の状態だけに使う。
- **Do** 状態は色に加えて、文字か形でも示す。
- **Do** ライトとダークの両方の値を定義する。
- **Do** 立体感を足すときは、薄い影を1段までにする。

### Don't:

- **Don't** グラデーション、光る効果、大きな動きなどの派手な装飾を使う。
- **Don't** 強調色を増やす。
- **Don't** 角ばった部品 (標準の四角いボタンや入力欄) を置く。
