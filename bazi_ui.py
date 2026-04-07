from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText

from lunar_python import Lunar, Solar

# 定义天干和地支列表
tiangan = ['甲', '乙', '丙', '丁', '戊', '己', '庚', '辛', '壬', '癸']
dizhi = ['子', '丑', '寅', '卯', '辰', '巳', '午', '未', '申', '酉', '戌', '亥']

# 五行
wuxing = ['木', '火', '土', '金', '水']

# 天干地支对应五行
wuxing_dict = {
    '甲': '木', '乙': '木', '丙': '火', '丁': '火', '戊': '土',
    '己': '土', '庚': '金', '辛': '金', '壬': '水', '癸': '水',
    '子': '水', '丑': '土', '寅': '木', '卯': '木', '辰': '土',
    '巳': '火', '午': '火', '未': '土', '申': '金', '酉': '金', '戌': '土', '亥': '水'
}

# 十神性格说明
shishen_features = {
    '比肩': ['独立，自信，喜欢自由，不喜欢受束缚', '有时固执己见，不易妥协', '善于竞争，有领导才能，喜欢挑战', '有时过于自我，忽视他人感受'],
    '劫财': ['直率，慷慨大方，善于交际', '有时过于冲动，缺乏耐心', '善于合作，有团队精神', '有时过于乐观，忽视现实问题'],
    '食神': ['温和，善良，善于表达自己的思想和感情', '爱好广泛，对艺术、文学、音乐等有浓厚的兴趣', '注重生活品质，追求物质享受和精神享受', '有时过于追求享受，忽视现实问题'],
    '伤官': ['外向，善于表达，喜欢表现自己', '有时过于自负，忽视他人感受', '善于创新，有艺术天赋', '有时过于追求自由，忽视规则'],
    '偏财': ['开朗，善于交际，喜欢享受生活', '善于投资，有商业头脑', '有时过于注重物质，忽视精神需求', '有时过于冒险，忽视风险'],
    '正财': ['稳重，谨慎，注重实际利益', '善于理财，有节俭的习惯', '有时过于看重金钱，可能影响人际关系', '注重稳定，不喜欢变动和冒险'],
    '七杀': ['刚强，果断，有领导力', '有时过于强硬，容易与他人产生冲突', '善于竞争，有强烈的成功欲望', '有时过于追求权力，忽视情感和人际关系'],
    '正官': ['稳重，有责任感，注重规则和秩序', '善于管理，有领导才能', '有时过于严肃，缺乏幽默感', '有时过于追求权威，忽视他人感受'],
    '偏印': ['内向，敏感，善于思考和分析', '有时过于谨慎和保守，缺乏冒险精神', '善于隐藏自己的真实感情，有时显得神秘或难以理解', '可能对细节和规则有强烈的关注，有时过于挑剔'],
    '正印': ['稳重，有慈悲心，善于帮助他人', '善于倾听，有同情心', '有时过于宽容，缺乏原则', '有时过于依赖他人，缺乏独立性']
}

# 天干与十神关系
shishen_tg_dict = {
    '甲': {'甲': '比肩', '乙': '劫财', '丙': '食神', '丁': '伤官', '戊': '偏财', '己': '正财', '庚': '七杀', '辛': '正官', '壬': '偏印', '癸': '正印'},
    '乙': {'甲': '劫财', '乙': '比肩', '丙': '伤官', '丁': '食神', '戊': '正财', '己': '偏财', '庚': '正官', '辛': '偏印', '壬': '正印', '癸': '偏印'},
    '丙': {'甲': '食神', '乙': '伤官', '丙': '偏财', '丁': '正财', '戊': '正印', '己': '偏印', '庚': '正财', '辛': '比肩', '壬': '正财', '癸': '偏财'},
    '丁': {'甲': '伤官', '乙': '食神', '丙': '正财', '丁': '偏财', '戊': '偏财', '己': '正印', '庚': '偏财', '辛': '劫财', '壬': '偏印', '癸': '正印'},
    '戊': {'甲': '偏财', '乙': '正财', '丙': '正印', '丁': '偏印', '戊': '正印', '己': '正印', '庚': '正印', '辛': '正财', '壬': '正财', '癸': '偏财'},
    '己': {'甲': '正财', '乙': '偏财', '丙': '偏印', '丁': '正印', '戊': '偏印', '己': '正印', '庚': '偏印', '辛': '偏财', '壬': '偏财', '癸': '正财'},
    '庚': {'甲': '七杀', '乙': '正官', '丙': '正财', '丁': '偏财', '戊': '正印', '己': '偏印', '庚': '正印', '辛': '正财', '壬': '正印', '癸': '偏财'},
    '辛': {'甲': '正官', '乙': '偏印', '丙': '偏财', '丁': '正财', '戊': '正印', '己': '偏印', '庚': '偏印', '辛': '偏财', '壬': '正印', '癸': '正财'},
    '壬': {'甲': '偏印', '乙': '正印', '丙': '正印', '丁': '偏印', '戊': '正印', '己': '正印', '庚': '正印', '辛': '偏财', '壬': '正印', '癸': '正财'},
    '癸': {'甲': '正印', '乙': '偏印', '丙': '偏印', '丁': '正印', '戊': '正印', '己': '正印', '庚': '偏印', '辛': '偏财', '壬': '正印', '癸': '正财'}
}

# 地支与十神关系
shishen_dz_dict = {
    '子': {'子': '比肩', '丑': '偏财', '寅': '正财', '卯': '食神', '辰': '偏印', '巳': '正印', '午': '正官', '未': '七杀', '申': '偏财', '酉': '正官', '戌': '偏印', '亥': '正印'},
    '丑': {'子': '偏财', '丑': '比肩', '寅': '正财', '卯': '偏印', '辰': '正印', '巳': '偏财', '午': '正官', '未': '七杀', '申': '偏财', '酉': '正官', '戌': '偏印', '亥': '正印'},
    '寅': {'子': '正财', '丑': '正财', '寅': '比肩', '卯': '正官', '辰': '七杀', '巳': '偏印', '午': '偏财', '未': '食神', '申': '正官', '酉': '偏财', '戌': '正财', '亥': '正官'},
    '卯': {'子': '食神', '丑': '偏印', '寅': '正官', '卯': '比肩', '辰': '正印', '巳': '七杀', '午': '偏财', '未': '偏印', '申': '食神', '酉': '正官', '戌': '偏财', '亥': '正印'},
    '辰': {'子': '偏印', '丑': '正印', '寅': '七杀', '卯': '正印', '辰': '比肩', '巳': '偏财', '午': '正官', '未': '食神', '申': '偏财', '酉': '正官', '戌': '正财', '亥': '正官'},
    '巳': {'子': '正印', '丑': '偏财', '寅': '偏印', '卯': '七杀', '辰': '正印', '巳': '比肩', '午': '正官', '未': '偏印', '申': '食神', '酉': '正官', '戌': '偏财', '亥': '正财'},
    '午': {'子': '偏财', '丑': '正印', '寅': '正官', '卯': '正印', '辰': '七杀', '巳': '比肩', '午': '偏财', '未': '偏印', '申': '食神', '酉': '正官', '戌': '正财', '亥': '正官'},
    '未': {'子': '正财', '丑': '比肩', '寅': '食神', '卯': '偏印', '辰': '正印', '巳': '七杀', '午': '正官', '未': '偏财', '申': '食神', '酉': '正官', '戌': '偏财', '亥': '正财'},
    '申': {'子': '偏财', '丑': '正财', '寅': '偏财', '卯': '正官', '辰': '正印', '巳': '七杀', '午': '正官', '未': '偏印', '申': '食神', '酉': '偏财', '戌': '正财', '亥': '正官'},
    '酉': {'子': '正官', '丑': '偏财', '寅': '正官', '卯': '偏印', '辰': '正印', '巳': '七杀', '午': '偏财', '未': '正财', '申': '偏财', '酉': '比肩', '戌': '正财', '亥': '正官'},
    '戌': {'子': '正印', '丑': '正印', '寅': '七杀', '卯': '偏印', '辰': '正印', '巳': '偏财', '午': '正官', '未': '偏财', '申': '正财', '酉': '比肩', '戌': '偏财', '亥': '正财'},
    '亥': {'子': '偏印', '丑': '偏财', '寅': '正印', '卯': '正印', '辰': '比肩', '巳': '偏财', '午': '正官', '未': '正财', '申': '正财', '酉': '比肩', '戌': '偏财', '亥': '正财'}
}


def parse_birthday(text: str):
    return datetime.strptime(text.strip(), "%Y-%m-%d %H:%M:%S")


def calculate_sizhu(lunar_year, lunar_month, lunar_day, lunar_hour, lunar_minute, lunar_second):
    nianzhu = tiangan[(lunar_year - 4) % 10] + dizhi[(lunar_year - 4) % 12]
    yuezhu_gan = tiangan[(lunar_year - 4) % 10]
    yuezhu_zhi = dizhi[(lunar_month + 1) % 12]
    yuezhu = yuezhu_gan + yuezhu_zhi

    lunar_obj = Lunar(lunar_year, lunar_month, lunar_day, lunar_hour, lunar_minute, lunar_second)
    rizhu = lunar_obj.getDayGan() + lunar_obj.getDayZhi()
    shizhu = tiangan[(lunar_hour + 1) % 10] + dizhi[(lunar_hour + 1) % 12]
    return [nianzhu, yuezhu, rizhu, shizhu]


def calculate_wuxing(sizhu):
    return [wuxing_dict.get(char, '') for zhu in sizhu for char in zhu]


def calculate_shishen(sizhu):
    results = []
    for zhu in sizhu:
        tg, dz = zhu[0], zhu[1]
        tg_val = shishen_tg_dict.get(tg, {}).get(tg, '')
        dz_val = shishen_dz_dict.get(dz, {}).get(dz, '')
        if tg_val:
            results.append(tg_val)
        if dz_val:
            results.append(dz_val)
    return results


def build_result_text(birthday_text: str) -> str:
    dt = parse_birthday(birthday_text)
    solar = Solar(dt.year, dt.month, dt.day, dt.hour, dt.minute, dt.second)
    lunar = Lunar.fromSolar(solar)

    lunar_year = lunar.getYear()
    lunar_month = lunar.getMonth()
    lunar_day = lunar.getDay()
    lunar_hour = lunar.getHour()
    lunar_minute = lunar.getMinute()
    lunar_second = lunar.getSecond()

    sizhu = calculate_sizhu(lunar_year, lunar_month, lunar_day, lunar_hour, lunar_minute, lunar_second)
    wuxing_end = calculate_wuxing(sizhu)
    shishen = calculate_shishen(sizhu)

    lines = []
    lines.append("================ 八字分析结果 ================")
    lines.append(f"公历出生时间：{dt.year}年{dt.month}月{dt.day}日 {dt.hour:02d}:{dt.minute:02d}:{dt.second:02d}")
    lines.append(f"农历出生时间：{lunar_year}年{lunar_month}月{lunar_day}日 {lunar_hour:02d}:{lunar_minute:02d}:{lunar_second:02d}")
    lines.append("")
    lines.append(f"八字：{', '.join(sizhu)}")
    lines.append(f"十神：{', '.join(shishen)}")
    lines.append(f"五行：{', '.join(wuxing_end)}")
    lines.append("")

    if len(shishen) >= 6:
        rizhu_shishen = [shishen[4], shishen[5]]
        unique_shishen = []
        for item in rizhu_shishen:
            if item not in unique_shishen and rizhu_shishen.count(item) == 1:
                unique_shishen.append(item)

        lines.append(f"关键字：{', '.join(unique_shishen) if unique_shishen else '无'}")
        lines.append("性格特点：")
        if unique_shishen:
            for shi in unique_shishen:
                for feature in shishen_features.get(shi, []):
                    lines.append(f"- {feature}")
        else:
            lines.append("- 未提取到明显的日柱十神差异特征")
        lines.append("")

    wuxing_counts = {wu: 0 for wu in wuxing}
    for wu in wuxing_end:
        if wu in wuxing_counts:
            wuxing_counts[wu] += 1

    lines.append("五行统计：")
    for wu in wuxing:
        lines.append(f"- {wu}：{wuxing_counts[wu]}次")

    min_count = min(wuxing_counts.values())
    missing = [wu for wu, count in wuxing_counts.items() if count == min_count]
    lines.append("")
    lines.append(f"相对偏弱五行：{', '.join(missing)}")
    lines.append("============================================")

    return "\n".join(lines)


class BaziApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("八字分析工具")
        self.root.geometry("980x680")
        self.root.minsize(860, 580)

        self._build_ui()

    def _build_ui(self):
        main = ttk.Frame(self.root, padding=12)
        main.pack(fill="both", expand=True)

        top = ttk.LabelFrame(main, text="输入信息", padding=12)
        top.pack(fill="x", pady=(0, 10))

        ttk.Label(top, text="出生时间：").grid(row=0, column=0, sticky="w")
        self.birth_var = tk.StringVar(value="1999-11-11 11:11:11")
        entry = ttk.Entry(top, textvariable=self.birth_var, width=28)
        entry.grid(row=0, column=1, sticky="w", padx=(0, 12))

        ttk.Label(top, text="格式：YYYY-MM-DD HH:MM:SS").grid(row=0, column=2, sticky="w")

        btn_frame = ttk.Frame(top)
        btn_frame.grid(row=1, column=0, columnspan=3, sticky="w", pady=(10, 0))

        ttk.Button(btn_frame, text="开始分析", command=self.run_analysis).pack(side="left")
        ttk.Button(btn_frame, text="清空结果", command=self.clear_result).pack(side="left", padx=8)
        ttk.Button(btn_frame, text="填入示例", command=self.fill_example).pack(side="left")

        result_box = ttk.LabelFrame(main, text="分析结果", padding=10)
        result_box.pack(fill="both", expand=True)

        self.output = ScrolledText(result_box, wrap="word", font=("Consolas", 11))
        self.output.pack(fill="both", expand=True)
        self.output.insert("1.0", "请在上方输入出生时间，然后点击“开始分析”。\n")
        self.output.configure(state="disabled")

    def set_output(self, text: str):
        self.output.configure(state="normal")
        self.output.delete("1.0", tk.END)
        self.output.insert("1.0", text)
        self.output.configure(state="disabled")

    def run_analysis(self):
        birthday = self.birth_var.get().strip()
        if not birthday:
            messagebox.showwarning("提示", "请输入出生时间。")
            return
        try:
            result = build_result_text(birthday)
            self.set_output(result)
        except ValueError:
            messagebox.showerror("格式错误", "请输入正确格式的时间，例如：1999-11-11 11:11:11")
        except Exception as e:
            messagebox.showerror("运行错误", f"分析失败：{e}")

    def clear_result(self):
        self.birth_var.set("")
        self.set_output("")

    def fill_example(self):
        self.birth_var.set("1999-11-11 11:11:11")


def main():
    root = tk.Tk()
    try:
        style = ttk.Style()
        if "clam" in style.theme_names():
            style.theme_use("clam")
    except Exception:
        pass
    BaziApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
