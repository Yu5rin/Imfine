"""角の丸い部品。tkinter の標準部品は角を丸められないため、PIL で描いて重ねる。

色はテーマが変わるたびに set_colors で渡し直す。
"""
import tkinter as tk
import tkinter.font as tkfont

from PIL import Image, ImageDraw, ImageTk

# なめらかに描くための拡大率 (大きく描いてから縮小する)
_S = 4


def rounded_image(master, w: int, h: int, radius: int, outer: str, fill: str,
                  border: str, width: int = 1) -> ImageTk.PhotoImage:
    """角の丸い四角。外側は outer で塗る (透過に頼らず、縁をなめらかにするため)。"""
    img = Image.new('RGB', (w * _S, h * _S), outer)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w * _S - 1, h * _S - 1], radius=radius * _S,
                        fill=fill, outline=border, width=width * _S)
    return ImageTk.PhotoImage(img.resize((w, h), Image.LANCZOS), master=master)


def chevrons_image(master, w: int, h: int, fill: str, color: str) -> ImageTk.PhotoImage:
    """時刻欄の上下の山形。tkinter の線は縁がギザギザになるため PIL で描く。"""
    img = Image.new('RGB', (w * _S, h * _S), fill)
    d = ImageDraw.Draw(img)
    width = max(2, round(w / 9)) * _S
    cx, mid, half = w * _S / 2, h * _S / 2, w * _S * .25
    rise, gap = half * .7, max(h * .14, 2) * _S
    for sign in (-1, 1):
        base, tip = mid + sign * gap, mid + sign * (gap + rise)
        points = [(cx - half, base), (cx, tip), (cx + half, base)]
        d.line(points, fill=color, width=width, joint='curve')
        for x, y in (points[0], points[2]):  # 線の端を丸める
            d.ellipse([x - width / 2, y - width / 2, x + width / 2, y + width / 2],
                      fill=color)
    return ImageTk.PhotoImage(img.resize((w, h), Image.LANCZOS), master=master)


def indicator_image(master, scale: float, checked: bool, focused: bool,
                    colors: dict, radio: bool = False) -> ImageTk.PhotoImage:
    """チェックボックス (角丸) とラジオボタン (丸) の印。右側に文字との間隔を含む。

    colors: surface / box / border / mark / focus
    """
    size = max(12, round(20 * scale))
    gap = max(4, round(8 * scale))
    w = size * _S
    img = Image.new('RGB', ((size + gap) * _S, w), colors['surface'])
    d = ImageDraw.Draw(img)
    line = max(1, round(scale)) * _S

    def shape(inset, radius, **kw):
        box = [inset, inset, w - 1 - inset, w - 1 - inset]
        if radio:
            d.ellipse(box, **kw)
        else:
            d.rounded_rectangle(box, radius=radius, **kw)

    if focused:
        shape(0, w * 7 // 20, outline=colors['focus'], width=line)
    inset = 2 * line
    fill = colors['mark'] if checked and not radio else colors['box']
    outline = colors['mark'] if checked else colors['border']
    shape(inset, w // 4, fill=fill, outline=outline, width=line)
    if checked and radio:
        shape(w * 3 // 10, 0, fill=colors['mark'])
    elif checked:
        d.line([(w * .30, w * .52), (w * .44, w * .66), (w * .71, w * .37)],
               fill=colors['box'], width=2 * line, joint='curve')
    return ImageTk.PhotoImage(img.resize((size + gap, size), Image.LANCZOS), master=master)


class RoundedFrame(tk.Frame):
    """角の丸い枠。中身は普通に pack する (大きさは中身に合わせて決まる)。

    四隅に丸い角の絵を重ね、辺は 1px の線にする。中身は radius 以上内側に置くこと。
    """

    def __init__(self, parent, radius: int):
        super().__init__(parent, bd=0, highlightthickness=0)
        self._r = radius
        self._images: list = []
        self._edges = [tk.Frame(self, bd=0) for _ in range(4)]
        self._corners = [tk.Label(self, bd=0, padx=0, pady=0, highlightthickness=0)
                         for _ in range(4)]
        top, bottom, left, right = self._edges
        r = radius
        top.place(x=r, y=0, relwidth=1, width=-2 * r, height=1)
        bottom.place(x=r, rely=1, y=-1, relwidth=1, width=-2 * r, height=1)
        left.place(x=0, y=r, width=1, relheight=1, height=-2 * r)
        right.place(relx=1, x=-1, y=r, width=1, relheight=1, height=-2 * r)
        for label, anchor, relx, rely in zip(self._corners, ('nw', 'ne', 'sw', 'se'),
                                             (0, 1, 0, 1), (0, 0, 1, 1)):
            label.place(relx=relx, rely=rely, anchor=anchor, width=r, height=r)

    def set_colors(self, outer: str, fill: str, border: str) -> None:
        self.configure(bg=fill)
        for edge in self._edges:
            edge.configure(bg=border)
        r = self._r
        img = Image.new('RGB', (2 * r * _S, 2 * r * _S), outer)
        ImageDraw.Draw(img).ellipse([0, 0, 2 * r * _S - 1, 2 * r * _S - 1],
                                    fill=fill, outline=border, width=_S)
        img = img.resize((2 * r, 2 * r), Image.LANCZOS)
        boxes = ((0, 0, r, r), (r, 0, 2 * r, r), (0, r, r, 2 * r), (r, r, 2 * r, 2 * r))
        self._images = [ImageTk.PhotoImage(img.crop(b), master=self) for b in boxes]
        for label, image in zip(self._corners, self._images):
            label.configure(image=image, bg=fill)


class RoundButton(tk.Canvas):
    """丸端のボタン (スイッチと同じ形)。クリック・Space・Enter で押す。"""

    def __init__(self, parent, text: str, command, font: tuple, scale: float):
        f = tkfont.Font(root=parent, font=font)
        self._bw = f.measure(text) + 2 * round(14 * scale)
        self._bh = f.metrics('linespace') + 2 * round(5 * scale)
        self._line = max(1, round(scale))
        super().__init__(parent, width=self._bw, height=self._bh, bd=0,
                         highlightthickness=0, takefocus=1, cursor='hand2')
        self._command = command
        self._enabled = True
        self._hover = False
        self._focused = False
        self._colors: dict = {}
        self._image = None
        self._bg_item = self.create_image(0, 0, anchor='nw')
        self._text_item = self.create_text(self._bw / 2, self._bh / 2, text=text, font=font)
        self.bind('<Enter>', lambda _: self._set(hover=True))
        self.bind('<Leave>', lambda _: self._set(hover=False))
        self.bind('<FocusIn>', lambda _: self._set(focused=True))
        self.bind('<FocusOut>', lambda _: self._set(focused=False))
        self.bind('<ButtonRelease-1>', self._release)
        self.bind('<space>', lambda _: self.invoke())
        self.bind('<Return>', lambda _: self.invoke())

    def _release(self, event) -> None:
        # ボタンの外で指を離したときは押さない
        if 0 <= event.x < self._bw and 0 <= event.y < self._bh:
            self.invoke()

    def invoke(self) -> None:
        if self._enabled and self._command:
            self._command()

    def set_enabled(self, enabled: bool) -> None:
        self._enabled = enabled
        self.configure(cursor='hand2' if enabled else 'arrow')
        self._redraw()

    def set_colors(self, outer: str, fill: str, hover: str, border: str,
                   text: str, disabled: str, focus: str) -> None:
        self._colors = {'outer': outer, 'fill': fill, 'hover': hover, 'border': border,
                        'text': text, 'disabled': disabled, 'focus': focus}
        self.configure(bg=outer)
        self._redraw()

    def _set(self, hover=None, focused=None) -> None:
        if hover is not None:
            self._hover = hover
        if focused is not None:
            self._focused = focused
        self._redraw()

    def _redraw(self) -> None:
        c = self._colors
        if not c:
            return
        self._image = rounded_image(
            self, self._bw, self._bh, self._bh // 2, c['outer'],
            c['hover'] if self._hover and self._enabled else c['fill'],
            c['focus'] if self._focused else c['border'],
            self._line * (2 if self._focused else 1))
        self.itemconfigure(self._bg_item, image=self._image)
        self.itemconfigure(self._text_item,
                           fill=c['text'] if self._enabled else c['disabled'])


class TimeField(RoundedFrame):
    """角の丸い数値の入力欄。上下の矢印、↑↓キー、マウスホイールで増減する。"""

    REPEAT_DELAY_MS = 400
    REPEAT_MS = 80

    def __init__(self, parent, var: tk.StringVar, maxval: int, validate_cmd,
                 commit, font: tuple, scale: float):
        super().__init__(parent, radius=max(6, round(12 * scale)))
        self._var = var
        self._max = maxval
        self._commit = commit
        self._enabled = True
        self._repeat_id = None
        self._colors: dict = {}
        self.invalid = False

        pad = max(6, round(12 * scale))
        self.entry = tk.Entry(self, textvariable=var, width=3, justify='center',
                              font=font, relief='flat', bd=0, highlightthickness=0,
                              validate='key', validatecommand=validate_cmd)
        self.entry.pack(side='left', padx=(pad, 0), pady=round(5 * scale))
        # 欄より高くすると枠の角に重なって形が崩れるので、数字の欄と同じ高さにする
        self._aw, self._ah = round(18 * scale), self.entry.winfo_reqheight()
        self.arrows = tk.Canvas(self, width=self._aw, height=self._ah, bd=0,
                                highlightthickness=0, cursor='hand2')
        self.arrows.pack(side='left', padx=(0, pad // 2))
        self.arrows.is_time_arrows = True
        self.arrows.bind('<ButtonPress-1>', self._press)
        self.arrows.bind('<ButtonRelease-1>', lambda _: self._stop_repeat())
        self.entry.bind('<FocusIn>', lambda _: self._redraw())
        self.entry.bind('<FocusOut>', lambda _: (self._commit(), self._redraw()))
        self.entry.bind('<Return>', lambda _: self._commit())
        self.entry.bind('<Up>', lambda _: self.step(1))
        self.entry.bind('<Down>', lambda _: self.step(-1))
        for widget in (self.entry, self.arrows):
            widget.bind('<MouseWheel>', lambda e: self.step(1 if e.delta > 0 else -1))
            widget.bind('<Button-4>', lambda _: self.step(1))
            widget.bind('<Button-5>', lambda _: self.step(-1))

    def step(self, delta: int) -> str:
        if self._enabled:
            text = self._var.get()
            value = int(text) if text.isdigit() and int(text) <= self._max else 0
            self._var.set(f'{(value + delta) % (self._max + 1):02d}')
            self._commit()
        return 'break'

    def _press(self, event) -> None:
        delta = 1 if event.y < self._ah / 2 else -1
        self._stop_repeat()
        self.step(delta)

        def repeat():
            self.step(delta)
            self._repeat_id = self.after(self.REPEAT_MS, repeat)

        self._repeat_id = self.after(self.REPEAT_DELAY_MS, repeat)

    def _stop_repeat(self) -> None:
        if self._repeat_id is not None:
            self.after_cancel(self._repeat_id)
            self._repeat_id = None

    def set_enabled(self, enabled: bool) -> None:
        self._enabled = enabled
        self._stop_repeat()
        self.entry.configure(state='normal' if enabled else 'disabled')
        self.arrows.configure(cursor='hand2' if enabled else 'arrow')
        self._redraw()

    def set_invalid(self, invalid: bool) -> None:
        self.invalid = invalid
        self._redraw()

    def set_field_colors(self, outer: str, fill: str, warn: str, border: str,
                         focus: str, text: str, disabled: str,
                         select: str) -> None:
        self._colors = {'outer': outer, 'fill': fill, 'warn': warn, 'border': border,
                        'focus': focus, 'text': text, 'disabled': disabled,
                        'select': select}
        self._redraw()

    def _redraw(self) -> None:
        c = self._colors
        if not c:
            return
        fill = c['warn'] if self.invalid else c['fill']
        focused = str(self.tk.call('focus')) == str(self.entry)
        self.set_colors(c['outer'], fill, c['focus'] if focused else c['border'])
        self.entry.configure(bg=fill, fg=c['text'], insertbackground=c['text'],
                             disabledbackground=fill, disabledforeground=c['disabled'],
                             selectbackground=c['select'], selectforeground='#FFFFFF')
        a, w, h = self.arrows, self._aw, self._ah
        a.configure(bg=fill)
        a.delete('all')
        self._chevrons = chevrons_image(a, w, h, fill,
                                        c['text'] if self._enabled else c['disabled'])
        a.create_image(0, 0, image=self._chevrons, anchor='nw')
