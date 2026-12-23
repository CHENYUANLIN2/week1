# 第 1 周：Python 数据科学环境 + 数据清洗

这一周你完成两件事：**搭好环境** + **用 Pandas 清洗一个数据集**。所有文件都在这个 `week1` 目录下。

## 目录结构

```
week1/
├── .venv/                      # 独立 Python 环境（已建好）
├── data/
│   ├── titanic.csv             # 原始数据（174 行 × 15 列）
│   └── titanic_clean.csv       # 清洗后数据（165 行 × 18 列，零缺失）
├── clean_titanic.py            # 完整清洗脚本（带详细注释）
├── notebooks/
│   └── week1_cleaning.ipynb    # 交互式 notebook（Jupyter 装好后用）
└── README.md                   # 本文件
```

## 一、环境说明

- Python 3.13.14，虚拟环境在 `.venv/`，已装好：
  - `numpy 2.5.5` — 数值计算
  - `pandas 3.1.2` — 数据处理（本周主角）
  - `matplotlib 3.11.2` — 画图
  - `jupyterlab 4.7.0` — 交互式笔记本（已就绪）

**先确认你用的是哪个终端**，不同终端写法不同（用绝对路径最省事，不用先 cd）：

- **PowerShell**（Win10/11 默认）：调用带引号的程序前要加 `&`
  ```powershell
  & "C:\Users\chen\WorkBuddy\2026-12-21-15-14-25\week1\.venv\Scripts\python.exe" --version
  ```
- **cmd**：不需要 `&`
  ```cmd
  "C:\Users\chen\WorkBuddy\2026-12-21-15-14-25\week1\.venv\Scripts\python.exe" --version
  ```
- **Git Bash**：先 `cd` 到 week1，再用相对路径
  ```bash
  cd /c/Users/chen/WorkBuddy/2026-12-21-15-14-25/week1
  .venv/Scripts/python.exe --version
  ```

也可以激活环境后直接敲 `python`：Git Bash 用 `source .venv/Scripts/activate`，cmd 用 `.venv\Scripts\activate.bat`，PowerShell 用 `& ".\.venv\Scripts\Activate.ps1"`（若提示禁止运行脚本，先执行 `Set-ExecutionPolicy -Scope Process Bypass`）。

## 二、怎么运行清洗脚本

下面以 **PowerShell** 为例（其他终端把开头的 `&` 去掉，或按上面换成 Bash 写法）：

```powershell
& "C:\Users\chen\WorkBuddy\2026-12-21-15-14-25\week1\.venv\Scripts\python.exe" "C:\Users\chen\WorkBuddy\2026-12-21-15-14-25\week1\clean_titanic.py"
```

脚本会打印每一步的过程，并把清洗结果保存到 `data/titanic_clean.csv`。

## 三、清洗脚本做了什么（8 个步骤）

| 步骤 | 内容 | 关键代码 |
|---|---|---|
| 1 | 读取数据 | `pd.read_csv()` |
| 2 | 整体探查 | `df.info()` / `df.describe()` |
| 3 | 缺失值处理 | `isna().sum()` → 数值用中位数、类别用众数 `fillna()` |
| 4 | 重复值处理 | `duplicated()` → `drop_duplicates()` |
| 5 | 异常值检查 | IQR 规则识别，只标记不删除 |
| 6 | 类型转换 | `astype('category')`、字符串映射成 0/1 |
| 7 | 派生特征 | `family_size`、`is_alone` |
| 8 | 保存 | `to_csv()` |

**本周数据结果**：原始 174 行 → 去掉 9 行重复 → 165 行；缺失值全部填充；新增 3 个特征列。

## 四、几个要记住的概念

- **缺失值**：数值列用中位数（抗异常），类别列用众数。不要一律删行，会丢信息。
- **异常值 ≠ 错误**：票价 263 是头等舱真实数据，所以只标记不删除。
- **重复值**：`duplicated()` 检查，`drop_duplicates()` 删除。
- **特征工程**：用已有列组合出新列（如家庭人数），是提升模型效果的关键手段。

## 五、下一步（你可以自己试）

1. 用 `matplotlib` 画一张票价分布直方图：`df['fare'].hist()`
2. 统计不同舱位（`pclass`）的生存率
3. 把清洗流程改成函数，方便复用

## 附：怎么打开 Jupyter notebook

JupyterLab 已装好，直接带上 notebook 的绝对路径启动，就不需要在文件浏览器里找了：

**PowerShell**（注意开头的 `&`）：
```powershell
& "C:\Users\chen\WorkBuddy\2026-12-21-15-14-25\week1\.venv\Scripts\python.exe" -m jupyter lab "C:\Users\chen\WorkBuddy\2026-12-21-15-14-25\week1\notebooks\week1_cleaning.ipynb"
```

**cmd**：把上面开头的 `& ` 去掉即可。

**Git Bash**：
```bash
cd /c/Users/chen/WorkBuddy/2026-12-21-15-14-25/week1
.venv/Scripts/python.exe -m jupyter lab notebooks/week1_cleaning.ipynb
```

如果只运行 `jupyter lab` 不带文件参数，浏览器打开后需要双击左侧的 `notebooks` 文件夹才能看到 `week1_cleaning.ipynb`。

notebook 里的数据路径是 `../data/titanic.csv`（相对 notebooks 子目录回退一层），已经用 nbclient 实际跑通：20 个 cell 全部成功、0 错误、图表正常显示。
