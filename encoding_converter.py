import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import chardet
import os

# 支持的编码列表（可扩展）
ENCODINGS = [
    'utf-8',
    'gbk',
    'gb2312',
    'big5',
    'iso-8859-1',
    'ascii',
    'utf-16',
    'utf-32',
    'shift_jis',
    'euc-kr'
]

class EncodingConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("文件编码转换工具")
        self.root.geometry("700x400")
        self.root.resizable(True, True)

        # 文件路径列表
        self.file_paths = []

        self.create_widgets()

    def create_widgets(self):
        # 选择文件按钮
        btn_select = tk.Button(self.root, text="选择文件", command=self.select_files)
        btn_select.pack(pady=10)

        # 文件列表框
        self.listbox = tk.Listbox(self.root, selectmode=tk.EXTENDED, height=8)
        self.listbox.pack(fill=tk.BOTH, expand=True, padx=20, pady=5)

        # 检测编码按钮
        btn_detect = tk.Button(self.root, text="检测编码", command=self.detect_encodings)
        btn_detect.pack(pady=5)

        # 编码选择区域
        frame_enc = tk.Frame(self.root)
        frame_enc.pack(pady=10)

        tk.Label(frame_enc, text="源编码:").grid(row=0, column=0, padx=5)
        self.src_encoding = ttk.Combobox(frame_enc, values=ENCODINGS, width=15)
        self.src_encoding.set('自动检测')
        self.src_encoding.grid(row=0, column=1, padx=5)

        tk.Label(frame_enc, text="目标编码:").grid(row=0, column=2, padx=5)
        self.dst_encoding = ttk.Combobox(frame_enc, values=ENCODINGS, width=15)
        self.dst_encoding.set('utf-8')
        self.dst_encoding.grid(row=0, column=3, padx=5)

        # 转换选项
        self.overwrite_var = tk.BooleanVar(value=False)
        chk_overwrite = tk.Checkbutton(self.root, text="覆盖原文件（否则另存为 *_converted）", variable=self.overwrite_var)
        chk_overwrite.pack()

        # 转换按钮
        btn_convert = tk.Button(self.root, text="开始转换", command=self.convert_files, bg="#4CAF50", fg="white")
        btn_convert.pack(pady=15)

        # 状态栏
        self.status = tk.Label(self.root, text="就绪", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status.pack(side=tk.BOTTOM, fill=tk.X)

    def select_files(self):
        files = filedialog.askopenfilenames(title="选择要转换的文件")
        if files:
            self.file_paths = list(files)
            self.listbox.delete(0, tk.END)
            for f in self.file_paths:
                self.listbox.insert(tk.END, f)
            self.status.config(text=f"已选择 {len(self.file_paths)} 个文件")

    def detect_encodings(self):
        if not self.file_paths:
            messagebox.showwarning("警告", "请先选择文件！")
            return

        results = []
        for f in self.file_paths:
            try:
                with open(f, 'rb') as fp:
                    raw_data = fp.read()
                    result = chardet.detect(raw_data)
                    encoding = result['encoding'] or 'unknown'
                    confidence = result['confidence']
                    results.append(f"{os.path.basename(f)}: {encoding} (置信度: {confidence:.2%})")
            except Exception as e:
                results.append(f"{os.path.basename(f)}: 检测失败 - {str(e)}")

        # 显示结果
        detail = "\n".join(results)
        messagebox.showinfo("编码检测结果", detail)

    def convert_files(self):
        if not self.file_paths:
            messagebox.showwarning("警告", "请先选择文件！")
            return

        src_enc = self.src_encoding.get()
        dst_enc = self.dst_encoding.get()

        if dst_enc not in ENCODINGS:
            messagebox.showerror("错误", "请选择有效的目标编码！")
            return

        success_count = 0
        for f in self.file_paths:
            try:
                # 读取原始内容
                if src_enc == '自动检测':
                    with open(f, 'rb') as fp:
                        raw_data = fp.read()
                        detected = chardet.detect(raw_data)
                        read_enc = detected['encoding']
                        if read_enc is None:
                            raise ValueError("无法检测编码")
                else:
                    read_enc = src_enc

                # 以检测到的或指定的编码读取
                with open(f, 'r', encoding=read_enc, errors='replace') as fp:
                    content = fp.read()

                # 写入新编码
                if self.overwrite_var.get():
                    output_path = f
                else:
                    base, ext = os.path.splitext(f)
                    output_path = f"{base}_converted{ext}"

                with open(output_path, 'w', encoding=dst_enc, errors='strict') as fp:
                    fp.write(content)

                success_count += 1

            except Exception as e:
                messagebox.showerror("转换错误", f"文件 {os.path.basename(f)} 转换失败:\n{str(e)}")
                continue

        self.status.config(text=f"转换完成！成功 {success_count}/{len(self.file_paths)} 个文件")
        messagebox.showinfo("完成", f"成功转换 {success_count} 个文件！")

if __name__ == "__main__":
    root = tk.Tk()
    app = EncodingConverterApp(root)
    root.mainloop()