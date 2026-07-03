# 代码迁移计划

## 文件映射

### `vptoolkit/data/` - 数据获取层

| 新文件 | 来源 | 说明 |
|--------|------|------|
| `vptoolkit/data/fetcher_base.py` | 新建 | 抽象基类，定义 fetch() 接口 |
| `vptoolkit/data/nvd_fetcher.py` | `src/nvd_ablation.py` | NVD CVE 数据获取 |
| `vptoolkit/data/epss_fetcher.py` | `src/epss_downloader.py` | EPSS 分数获取 |
| `vptoolkit/data/kev_fetcher.py` | `scripts/data/download_kev.py` | KEV catalog 获取 |

### `vptoolkit/alignment/` - 时间对齐引擎（核心创新）

| 新文件 | 来源 | 说明 |
|--------|------|------|
| `vptoolkit/alignment/snapshot.py` | 新建 | SnapshotSimulator 类 |
| `vptoolkit/alignment/aligner.py` | `src/temporal_alignment.py` | 重构 TemporalAligner |

### `vptoolkit/ranking/` - 排名与修正

| 新文件 | 来源 | 说明 |
|--------|------|------|
| `vptoolkit/ranking/epss_ranker.py` | `src/strategies.py` | EPSSRanker |
| `vptoolkit/ranking/boost.py` | `src/strategies.py` | LifecycleBoost |

### `vptoolkit/evaluation/` - 评估指标

| 新文件 | 来源 | 说明 |
|--------|------|------|
| `vptoolkit/evaluation/hit_rate.py` | `src/evaluation.py` | HitRateEvaluator |
| `vptoolkit/evaluation/pareto.py` | `src/ranking_quality.py` | ParetoFrontierAnalyzer |
| `vptoolkit/evaluation/walk_forward.py` | `src/calibration.py` | WalkForwardCalibrator |
| `vptoolkit/evaluation/stats.py` | `scripts/analysis/statistical_tests.py` | StatisticalTests |

### `vptoolkit/viz/` - 可视化（通用，非论文特定）

| 新文件 | 来源 | 说明 |
|--------|------|------|
| `vptoolkit/viz/distribution.py` | `scripts/figures/plot_epss_distribution.py` | 分数分布图 |
| `vptoolkit/viz/trajectory.py` | `scripts/analysis/epss_evolution_analysis.py` | 时间序列轨迹 |
| `vptoolkit/viz/wflow.py` | `scripts/analysis/walk_forward_calibration.py` | Walk-Forward 结果 |
| `vptoolkit/viz/pareto.py` | `scripts/analysis/pareto_frontier.py` | Pareto 前沿 |

### 其他

| 新文件 | 来源 | 说明 |
|--------|------|------|
| `vptoolkit/config/default.yaml` | `project/config.yaml` | 默认配置 |

## 迁移注意事项

1. **移除论文特定逻辑** - 删除所有只服务于论文实验的代码
2. **解耦配置** - 移除对 `project/src/config.py` 的依赖
3. **简化 API** - 公共接口应简洁易用，内部实现可复杂
4. **类型注解** - 添加必要的 type hints
5. **docstring** - 每个公共方法都需要 docstring
6. **日志** - 用 logging 替代 print
7. **测试** - 为核心类编写单元测试

## 推荐迁移顺序

1. `data/` - 数据获取（最独立）
2. `alignment/` - 时间对齐（核心创新）
3. `ranking/` - 排名与修正
4. `evaluation/` - 评估指标
5. `viz/` - 可视化
6. `config/` - 配置
7. `tests/` - 测试

## 预计工作量

约 10 个文件，每个文件 500-2000 行不等。
总代码量约 10000-15000 行（含重构和优化）。
