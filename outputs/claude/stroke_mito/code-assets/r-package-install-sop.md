# 代码资产：stroke_mito R 包安装 SOP

## 基本信息

- 来源课程/项目：生信作曲家非肿瘤暑期创新发文计划 ultra / stroke_mito
- 原始路径：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/装包.html`
- 生成日期：2026-05-24
- 质量状态：基于 HTML 中 R 代码块整理，尚未实际运行验证

## 适用场景

用于课程开始前配置 R/RStudio 和生信分析所需 R 包环境。覆盖 GEO 数据整理、差异分析、富集分析、可视化、生存分析、机器学习、单细胞和部分深度学习/可解释机器学习相关包。

## 安装前注意

- 建议使用 R 4.0.0 以上版本。
- Windows 用户建议用户名、R 安装路径和项目路径使用英文，避免中文路径导致装包失败。
- 新手按默认安装 R/RStudio 即可，优先使用英文界面。
- `Warning` 不等于失败；优先关注 `Error`。
- `library(pkg)` 报错通常表示包未安装；需要先 `install.packages()` 或 `BiocManager::install()`。

## 镜像设置

```r
options(BioC_mirror = "https://mirrors.ustc.edu.cn/bioc/")
options(CRAN = "https://mirrors.tuna.tsinghua.edu.cn/CRAN/")
```

## 基础安装原则

CRAN 包使用：

```r
install.packages("pkg")
```

Bioconductor 包使用：

```r
BiocManager::install("pkg", update = F, ask = F)
```

课程特别强调：`BiocManager::install()` 建议加 `update=F, ask=F`，避免频繁弹出更新提示。

## 第一批核心包

```r
install.packages("tidyverse")
library(tidyverse)

install.packages("ggplot2")
if(! require("tidyverse")) install.packages("tidyverse")

install.packages("BiocManager")
if(! require("clusterProfiler")) BiocManager::install("clusterProfiler", update = F, ask = F)
if(! require("limma")) BiocManager::install("limma", update = F, ask = F)
if(! require("Seurat")) BiocManager::install("Seurat", update = F, ask = F)
if(! require("GEOquery")) BiocManager::install("GEOquery", update = F, ask = F)
if(! require("hgu133plus2.db")) BiocManager::install("hgu133plus2.db", update = F, ask = F)
if(! require("org.Hs.eg.db")) BiocManager::install("org.Hs.eg.db")
```

## 常用 CRAN 包

```r
if(! require("data.table")) install.packages("data.table")
if(! require("survivalROC")) install.packages("survivalROC")
if(! require("devtools")) install.packages("devtools")
if(! require("reshape2")) install.packages("reshape2")
if(! require("ggplot2")) install.packages("ggplot2")
if(! require("pheatmap")) install.packages("pheatmap")
if(! require("ggfortify")) install.packages("ggfortify")
if(! require("stringr")) install.packages("stringr")
if(! require("survival")) install.packages("survival")
if(! require("survminer")) install.packages("survminer")
if(! require("lars")) install.packages("lars")
if(! require("glmnet")) install.packages("glmnet")
if(! require("ggpubr")) install.packages("ggpubr")
if(! require("caret")) install.packages("caret")
if(! require("tibble")) install.packages("tibble")
if(! require("cowplot")) install.packages("cowplot")
if(! require("timeROC")) install.packages("timeROC")
if(! require("randomForest")) install.packages("randomForest")
if(! require("ROCR")) install.packages("ROCR")
if(! require("Hmisc")) install.packages("Hmisc")
if(! require("ggstatsplot")) install.packages("ggstatsplot")
```

## RNA-seq 与差异分析相关 Bioconductor 包

```r
if(! require("airway")) BiocManager::install("airway")
if(! require("DESeq2")) BiocManager::install("DESeq2")
if(! require("edgeR")) BiocManager::install("edgeR")
```

## 可选 RTCGA 相关包

原文件标注“下面四个可以不装”：

```r
if(! require('RTCGA')) {
  BiocManager::install('RTCGA', ask = F, suppressUpdates = T)
}
if(! require('RTCGA.miRNASeq')) {
  BiocManager::install('RTCGA.miRNASeq', ask = F, suppressUpdates = T)
}
if(! require('RTCGA.mRNA')) {
  BiocManager::install('RTCGA.mRNA', ask = F, suppressUpdates = T)
}
if(! require('RTCGA.clinical')) {
  BiocManager::install('RTCGA.clinical', ask = F, suppressUpdates = T)
}
```

## 第二批扩展包

原文件提示根据前面经验安装到能 `library()` 为止：

```r
library(knitr)
library(kableExtra)
library(dplyr)
library(ggplot2)
library(tidyr)
library(janitor)
library(ggalluvial)
library(xgboost)
library(rBayesianOptimization)
library(Amelia)
library(patchwork)
library(SHAPforxgboost)
library(tidyquant)
library(tidyverse)
library(caret)
library(PRROC)
library(xgboostExplainer)
library(viridis)
library(xlsx)
```

其中 GitHub 包：

```r
remotes::install_github("AppliedDataSciencePartners/xgboostExplainer")
```

## 常见问题

| 问题 | 处理 |
|---|---|
| `library(pkg)` 报 Error | 说明包未安装或安装失败，先安装再加载 |
| `Warning` | 不一定失败，优先看是否有 `Error` |
| Bioconductor 反复要求更新 | `BiocManager::install(..., update=F, ask=F)` |
| Windows 弹出重启 R session | 课程建议点 yes；未弹出可继续 |
| macOS 编译耗时很久 | 原文件提示可能需要约 10 分钟，需耐心等待 |
| GitHub 包下载失败 | 可考虑本地安装包或配置网络后重试 |

## 风险检查

- [x] 依赖网络和镜像可用性
- [x] 依赖 R 版本
- [x] 部分包安装耗时较长
- [x] GitHub 包可能因网络失败
- [x] `Seurat` 等大包在旧 R 或低内存环境可能失败
- [ ] 尚未在当前 WSL 环境中完整运行验证

## 后续建议

1. 根据 day0-day6 脚本实际调用，整理“必装包”和“可选包”两级清单。
2. 在隔离 R 环境里运行安装检测脚本，只检测 `requireNamespace()`，不立即安装全部包。
3. 对 `IOBR-master.zip`、`CellChat-master.zip` 等本地安装包单独建立安装卡片。
