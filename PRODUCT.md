# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

配布先の、作者を知らない人も含む Windows 利用者。離席や資料を読んでいる間に、
モニターがスリープしたり Microsoft Teams が「退席中」になったりするのを防ぎたい。
説明を読まずに使えることが求められる。

## Product Purpose

モニターのスリープと Teams の「退席中」表示を防ぐ常駐ツール。配布して広く使われる
製品にする。成功とは、ワンクリックで ON/OFF でき、普段は邪魔にならず、今の状態が
一目で分かること。

## Positioning

インストール不要の exe 1つで動き、ON の間はスリープの抑止に加えて30秒ごとに
F15キーの押下とマウスの1px移動を送る。決まった時刻に自動で OFF にできる。

## Operating Context

タスクトレイに常駐する。左クリックで切り替え、左ダブルクリックでウィンドウを開き、
右クリックでメニューを出す。メイン画面と設定ウィンドウは必要なときだけ開く。

## Capabilities and Constraints

- Windows 10 / 11（64ビット）のデスクトップアプリ。Python 3.11 + tkinter で、
  PyInstaller で exe 1つにまとめる。Platform 欄の `web` は該当する値が無いための
  便宜上の指定で、Web 向けの機能（live、generate、HTML の検出）は使えない。
- exe は1つのまま、軽さを保つ。
- 設定と記録は exe の隣の data フォルダに保存し、フォルダごと持ち運べる。
- 自動更新は GitHub のリリースから行う。
- キー入力・マウス操作のシミュレーションは、企業環境では監視・検知の対象になり得る。
  この注意を隠さない。
- 主な機能と使い方は README.md が正。

## Brand Commitments

- 名前は「I'm fine」。
- アイコンは、ON が緑のチェック、OFF が灰色の一時停止。
- 画面の文言は日本語。状態は「ON / OFF」、入れ替えは「更新」と呼ぶ。

## Evidence on Hand

アイコンは icon_gen.py が生成する。利用者の声、利用者数、性能の数値は無いので、
作らない。

## Product Principles

1. ワンクリックの簡単さを最優先する。
2. 普段は目立たず常駐する。通知や確認は必要なときだけ出す。
3. ON か OFF か、いつ切れるかを一目で分かるようにする。
4. 説明を読まなくても使えるようにする。
5. exe 1つと軽さを崩さない。

## Accessibility & Inclusion

キーボードだけで ON/OFF を操作できること。状態は色だけに頼らず、形と文字でも示すこと。
