"""
第 1 周练习：用 Pandas 完成一次完整的数据清洗
数据集：Titanic 乘客数据（data/titanic.csv）
运行方式：.venv/Scripts/python.exe clean_titanic.py
"""

import sys
from pathlib import Path

import pandas as pd

# Windows 控制台中文输出不出乱码
sys.stdout.reconfigure(encoding="utf-8")

DATA = Path(__file__).parent / "data" / "titanic.csv"
OUT = Path(__file__).parent / "data" / "titanic_clean.csv"


def section(title):
    """打印一个分节标题，方便阅读输出。"""
    print(f"\n{'=' * 60}\n{title}\n{'=' * 60}")


# ---------------------------------------------------------------- 1. 读取数据
section("1. 读取数据")
df = pd.read_csv(DATA)
print(f"数据形状：{df.shape[0]} 行 × {df.shape[1]} 列")
print(f"列名：{list(df.columns)}")
print("\n前 5 行：")
print(df.head())

# ---------------------------------------------------------------- 2. 整体探查
section("2. 整体探查")
print("各列数据类型与非空数量：")
df.info()
print("\n数值列的统计描述：")
print(df.describe().round(2))

# ---------------------------------------------------------------- 3. 缺失值
section("3. 缺失值检查")
missing = df.isna().sum()
missing = missing[missing > 0].sort_values(ascending=False)
print("存在缺失的列及缺失数量：")
print(missing if len(missing) else "无缺失")

# 处理策略：
#   - age 是数值，用中位数填充（比均值更抗异常值）
#   - deck / embark_town 是类别，用众数填充
#   - 缺失太多的列（如 deck）也可以直接删除，这里演示填充
if "age" in df.columns:
    df["age"] = df["age"].fillna(df["age"].median())
for col in ["deck", "embark_town", "embarked"]:
    if col in df.columns and df[col].isna().any():
        df[col] = df[col].fillna(df[col].mode()[0])
print("\n填充后剩余缺失：", int(df.isna().sum().sum()))

# ---------------------------------------------------------------- 4. 重复值
section("4. 重复值检查")
dup = df.duplicated().sum()
print(f"完全重复的行数：{dup}")
if dup:
    df = df.drop_duplicates().reset_index(drop=True)
    print(f"去重后数据形状：{df.shape}")

# ---------------------------------------------------------------- 5. 异常值
section("5. 异常值检查（fare 票价）")
# 用箱线图的 IQR 规则识别异常值
q1, q3 = df["fare"].quantile([0.25, 0.75])
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
outliers = df[(df["fare"] < low) | (df["fare"] > high)]
print(f"票价合理区间：[{low:.2f}, {high:.2f}]")
print(f"检测到异常票价记录：{len(outliers)} 条")
print(outliers[["fare", "pclass", "sex"]].head())

# 注意：异常值不一定是错误，票价高可能是头等舱。
# 教学上我们只标记、不删除，避免丢失真实信息。
df["fare_is_outlier"] = ((df["fare"] < low) | (df["fare"] > high)).astype(int)

# ---------------------------------------------------------------- 6. 类型转换
section("6. 类型转换与特征整理")
# 把 survived / alive 这类布尔语义统一成 0/1
if "alive" in df.columns:
    df["alive"] = df["alive"].map({"yes": 1, "no": 0})
# 类别列转成 category，节省内存且语义清晰
for col in ["sex", "embarked", "class", "who"]:
    if col in df.columns:
        df[col] = df[col].astype("category")
print("转换后的数据类型：")
print(df.dtypes)

# ---------------------------------------------------------------- 7. 派生特征
section("7. 派生新特征（特征工程入门）")
# 家庭人数 = 兄弟姐妹/配偶 + 父母/子女 + 自己
df["family_size"] = df["sibsp"] + df["parch"] + 1
df["is_alone"] = (df["family_size"] == 1).astype(int)
print(df[["family_size", "is_alone"]].head())

# ---------------------------------------------------------------- 8. 保存
section("8. 保存清洗结果")
df.to_csv(OUT, index=False, encoding="utf-8-sig")
print(f"已保存到：{OUT}")
print(f"最终形状：{df.shape}")
print("\n清洗完成！下一步可以试着做探索性分析（EDA）和可视化。")
