import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image
import os
from generate_icon import generate_icon

class ImageProcessor:
    def __init__(self, root):
        self.root = root
        self.root.title("图片处理工具")
        self.root.geometry("700x500")
        self.root.minsize(600, 450)  # 设置最小窗口尺寸
        
        self.input_image_path = ""
        self.output_image_path = ""
        self.image = None
        self.original_aspect_ratio = 1.0  # 保存原始图片的宽高比
        
        self.create_widgets()
    
    def create_widgets(self):
        # 创建菜单栏
        menubar = tk.Menu(self.root)
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="打开图片", command=self.open_image)
        file_menu.add_command(label="保存图片", command=self.save_image)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self.root.quit)
        menubar.add_cascade(label="文件", menu=file_menu)
        self.root.config(menu=menubar)
        
        # 创建主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 图片选择区域
        image_frame = ttk.LabelFrame(main_frame, text="图片选择", padding="10")
        image_frame.pack(fill=tk.X, pady=5)
        
        self.image_path_var = tk.StringVar()
        ttk.Entry(image_frame, textvariable=self.image_path_var, width=50).pack(side=tk.LEFT, padx=5)
        ttk.Button(image_frame, text="浏览", command=self.open_image).pack(side=tk.LEFT, padx=5)
        
        # 功能选择区域
        func_frame = ttk.LabelFrame(main_frame, text="功能选择", padding="10")
        func_frame.pack(fill=tk.X, pady=5, expand=False)
        
        # 尺寸修改
        size_frame = ttk.Frame(func_frame, padding="5")
        size_frame.pack(fill=tk.X, pady=5, expand=False)
        
        ttk.Label(size_frame, text="尺寸修改: ").pack(side=tk.LEFT, padx=5, pady=5)
        ttk.Label(size_frame, text="宽度: ").pack(side=tk.LEFT, padx=5, pady=5)
        self.width_var = tk.StringVar()
        width_entry = ttk.Entry(size_frame, textvariable=self.width_var, width=10)
        width_entry.pack(side=tk.LEFT, padx=5, pady=5)
        
        ttk.Label(size_frame, text="高度: ").pack(side=tk.LEFT, padx=5, pady=5)
        self.height_var = tk.StringVar()
        height_entry = ttk.Entry(size_frame, textvariable=self.height_var, width=10)
        height_entry.pack(side=tk.LEFT, padx=5, pady=5)
        
        # 添加锁定纵横比选项
        self.keep_aspect_var = tk.BooleanVar(value=True)
        aspect_checkbox = ttk.Checkbutton(size_frame, text="锁定纵横比", variable=self.keep_aspect_var)
        aspect_checkbox.pack(side=tk.LEFT, padx=10, pady=5)
        
        ttk.Button(size_frame, text="修改尺寸", command=self.resize_image).pack(side=tk.LEFT, padx=10, pady=5)
        
        # 绑定输入事件，当锁定纵横比时自动计算
        width_entry.bind("<KeyRelease>", self.on_width_change)
        height_entry.bind("<KeyRelease>", self.on_height_change)
        
        # 质量压缩
        quality_frame = ttk.Frame(func_frame, padding="5")
        quality_frame.pack(fill=tk.X, pady=5, expand=False)
        
        ttk.Label(quality_frame, text="质量压缩: ").pack(side=tk.LEFT, padx=5, pady=5)
        ttk.Label(quality_frame, text="质量 (1-100): ").pack(side=tk.LEFT, padx=5, pady=5)
        self.quality_var = tk.StringVar(value="80")
        ttk.Entry(quality_frame, textvariable=self.quality_var, width=10).pack(side=tk.LEFT, padx=5, pady=5)
        
        ttk.Button(quality_frame, text="压缩质量", command=self.compress_image).pack(side=tk.LEFT, padx=10, pady=5)
        
        # 格式转换
        format_frame = ttk.Frame(func_frame, padding="5")
        format_frame.pack(fill=tk.X, pady=5, expand=False)
        
        ttk.Label(format_frame, text="格式转换: ").pack(side=tk.LEFT, padx=5, pady=5)
        self.format_var = tk.StringVar(value="JPEG")
        format_combobox = ttk.Combobox(format_frame, textvariable=self.format_var, values=["JPEG", "PNG", "BMP", "GIF"], state="readonly", width=10)
        format_combobox.pack(side=tk.LEFT, padx=5, pady=5)
        
        ttk.Button(format_frame, text="转换格式", command=self.convert_format).pack(side=tk.LEFT, padx=10, pady=5)
        
        # 生成ICO图标
        icon_frame = ttk.Frame(func_frame, padding="5")
        icon_frame.pack(fill=tk.X, pady=5, expand=False)
        
        ttk.Label(icon_frame, text="生成ICO图标: ").pack(side=tk.LEFT, padx=5, pady=5)
        ttk.Button(icon_frame, text="生成图标", command=self.generate_ico).pack(side=tk.LEFT, padx=10, pady=5)
        
        # 执行按钮
        btn_frame = ttk.Frame(main_frame, padding="5")
        btn_frame.pack(fill=tk.X, pady=10, expand=False, anchor=tk.N)
        
        # 添加一个分隔线，使按钮区域更明显
        ttk.Separator(main_frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=5)
        
        # 重新创建按钮区域，确保按钮始终可见
        btn_frame = ttk.Frame(main_frame, padding="5")
        btn_frame.pack(fill=tk.X, pady=10, expand=False, anchor=tk.N)
        
        ttk.Button(btn_frame, text="执行所有操作", command=self.process_image).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="保存图片", command=self.save_image).pack(side=tk.LEFT, padx=5)
        # 添加拉伸空间，确保按钮靠左显示
        ttk.Label(btn_frame, text="").pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # 状态标签
        self.status_var = tk.StringVar(value="就绪")
        ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W).pack(fill=tk.X, pady=5)
    
    def open_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("图片文件", "*.jpg *.jpeg *.png *.bmp *.gif"), ("所有文件", "*.*")]
        )
        if file_path:
            self.input_image_path = file_path
            self.image_path_var.set(file_path)
            try:
                self.image = Image.open(file_path)
                width, height = self.image.size
                # 保存原始宽高比
                self.original_aspect_ratio = width / height
                self.width_var.set(str(width))
                self.height_var.set(str(height))
                self.status_var.set(f"已打开图片: {os.path.basename(file_path)}, 尺寸: {width}x{height}")
            except Exception as e:
                messagebox.showerror("错误", f"打开图片失败: {str(e)}")
                self.status_var.set("打开图片失败")
    
    def on_width_change(self, event):
        """当宽度变化时，自动计算高度（如果锁定纵横比）"""
        if not self.keep_aspect_var.get():
            return
        
        try:
            width = int(self.width_var.get())
            # 根据原始宽高比计算高度
            height = int(round(width / self.original_aspect_ratio))
            # 只在值不同时更新，避免无限循环
            if str(height) != self.height_var.get():
                self.height_var.set(str(height))
        except ValueError:
            # 输入非数字时，不做处理
            pass
    
    def on_height_change(self, event):
        """当高度变化时，自动计算宽度（如果锁定纵横比）"""
        if not self.keep_aspect_var.get():
            return
        
        try:
            height = int(self.height_var.get())
            # 根据原始宽高比计算宽度
            width = int(round(height * self.original_aspect_ratio))
            # 只在值不同时更新，避免无限循环
            if str(width) != self.width_var.get():
                self.width_var.set(str(width))
        except ValueError:
            # 输入非数字时，不做处理
            pass
    
    def resize_image(self):
        if not self.image:
            messagebox.showwarning("警告", "请先打开一张图片")
            return
        
        try:
            width = int(self.width_var.get())
            height = int(self.height_var.get())
            self.image = self.image.resize((width, height), Image.LANCZOS)
            # 更新当前图片的宽高比
            self.original_aspect_ratio = width / height
            self.status_var.set(f"已调整尺寸为: {width}x{height}")
            messagebox.showinfo("成功", f"图片尺寸已调整为: {width}x{height}")
        except ValueError:
            messagebox.showerror("错误", "请输入有效的宽度和高度")
        except Exception as e:
            messagebox.showerror("错误", f"调整尺寸失败: {str(e)}")
    
    def compress_image(self):
        if not self.image:
            messagebox.showwarning("警告", "请先打开一张图片")
            return
        
        try:
            quality = int(self.quality_var.get())
            if quality < 1 or quality > 100:
                messagebox.showerror("错误", "质量值必须在1-100之间")
                return
            
            # 压缩质量不会立即改变图片对象，而是在保存时应用
            self.status_var.set(f"已设置压缩质量: {quality}")
            messagebox.showinfo("成功", f"压缩质量已设置为: {quality}")
        except ValueError:
            messagebox.showerror("错误", "请输入有效的质量值")
        except Exception as e:
            messagebox.showerror("错误", f"设置压缩质量失败: {str(e)}")
    
    def convert_format(self):
        if not self.image:
            messagebox.showwarning("警告", "请先打开一张图片")
            return
        
        try:
            format = self.format_var.get().lower()
            self.status_var.set(f"已设置输出格式: {format}")
            messagebox.showinfo("成功", f"输出格式已设置为: {format.upper()}")
        except Exception as e:
            messagebox.showerror("错误", f"设置输出格式失败: {str(e)}")
    
    def process_image(self):
        if not self.image:
            messagebox.showwarning("警告", "请先打开一张图片")
            return
        
        try:
            # 先调整尺寸
            width = int(self.width_var.get())
            height = int(self.height_var.get())
            self.image = self.image.resize((width, height), Image.LANCZOS)
            
            # 压缩质量会在保存时应用
            self.status_var.set(f"已完成所有操作: 尺寸 {width}x{height}, 质量 {self.quality_var.get()}, 格式 {self.format_var.get()}")
            messagebox.showinfo("成功", "图片处理完成，请保存图片")
        except Exception as e:
            messagebox.showerror("错误", f"处理图片失败: {str(e)}")
    
    def save_image(self):
        if not self.image:
            messagebox.showwarning("警告", "请先打开一张图片")
            return
        
        # 获取输出格式
        format = self.format_var.get().lower()
        file_ext = f".{format}"
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=file_ext,
            filetypes=[
                (f"{format.upper()}文件", f"*{file_ext}"),
                ("JPEG文件", "*.jpg *.jpeg"),
                ("PNG文件", "*.png"),
                ("BMP文件", "*.bmp"),
                ("GIF文件", "*.gif"),
                ("所有文件", "*.*")
            ]
        )
        
        if file_path:
            try:
                quality = int(self.quality_var.get())
                
                # 保存图片，根据格式设置不同的参数
                if format == "jpeg":
                    self.image.save(file_path, format="JPEG", quality=quality, optimize=True)
                elif format == "png":
                    # PNG格式使用compress_level参数，1-9
                    compress_level = max(1, min(9, int((100 - quality) / 10) + 1))
                    self.image.save(file_path, format="PNG", compress_level=compress_level)
                else:
                    self.image.save(file_path, format=format.upper())
                
                self.output_image_path = file_path
                self.status_var.set(f"已保存图片到: {os.path.basename(file_path)}")
                messagebox.showinfo("成功", "图片保存成功")
            except Exception as e:
                messagebox.showerror("错误", f"保存图片失败: {str(e)}")
                self.status_var.set("保存图片失败")
    
    def generate_ico(self):
        if not self.image:
            messagebox.showwarning("警告", "请先打开一张图片")
            return
        
        # 选择保存ICO文件的路径
        file_path = filedialog.asksaveasfilename(
            defaultextension=".ico",
            filetypes=[
                ("ICO文件", "*.ico"),
                ("所有文件", "*.*")
            ]
        )
        
        if file_path:
            try:
                # 保存当前图片为临时文件
                temp_path = "temp_icon_source.png"
                self.image.save(temp_path, format="PNG")
                
                # 调用generate_icon函数生成ICO
                success = generate_icon(temp_path, file_path)
                
                # 删除临时文件
                os.remove(temp_path)
                
                if success:
                    self.status_var.set(f"已生成ICO图标: {os.path.basename(file_path)}")
                    messagebox.showinfo("成功", "ICO图标生成成功")
                else:
                    messagebox.showerror("错误", "生成ICO图标失败")
                    self.status_var.set("生成ICO图标失败")
            except Exception as e:
                messagebox.showerror("错误", f"生成ICO图标失败: {str(e)}")
                self.status_var.set("生成ICO图标失败")

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageProcessor(root)
    root.mainloop()