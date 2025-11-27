# 🚀 Quick Start Guide

## Fast Track (30 minutes total)

### 1. Environment Check (1 min)
```bash
python check_setup.py
```

### 2. Execute Notebooks in Order

#### Notebook 1: Theory (5 min read)
```bash
jupyter notebook 00_theory_and_plan.ipynb
```
- Just read through (no execution needed)
- Understand the mathematical framework

#### Notebook 2: Setup (2 min)
```bash
jupyter notebook 01_data_and_models.ipynb
```
- Click "Run All" in Jupyter
- Downloads MNIST data
- Defines models and utilities

#### Notebook 3: Training (10 min)
```bash
jupyter notebook 02_training_experiments.ipynb
```
- Click "Run All" in Jupyter
- Trains 4 models (MLP/CNN × SGD/Adam)
- Saves checkpoints and plots

#### Notebook 4: Analysis (15 min)
```bash
jupyter notebook 03_loss_landscape_and_hessian.ipynb
```
- Click "Run All" in Jupyter
- Computes loss landscapes
- Estimates Hessian eigenvalues
- Generates comprehensive analysis

---

## 📊 What You'll Get

### Visualizations
- `training_curves.png` - 4 training runs compared
- `1d_interpolation.png` - Loss along optimization paths
- `2d_landscapes.png` - Contour plots of loss surfaces
- `sharpness_analysis.png` - Flatness comparisons

### Data Files
- `*_checkpoint.pt` - Trained model states
- `experiment_results.pkl` - Complete results dict
- `comprehensive_results.csv` - Summary table

### Key Metrics
- Test accuracy for each configuration
- Top Hessian eigenvalue (sharpness metric)
- Loss landscape smoothness
- Hypothesis test results

---

## 🎯 Expected Outcomes

### Hypothesis H1: SGD vs Adam
**Result**: SGD typically finds flatter minima (lower λ_max)

### Hypothesis H2: MLP vs CNN
**Result**: Different curvature profiles due to architecture

### Hypothesis H3: Smooth Paths
**Result**: Smooth loss decrease along interpolation

---

## 🔧 Troubleshooting

### If imports fail:
```bash
pip install torch torchvision numpy matplotlib pandas
```

### If CUDA out of memory:
- The code defaults to CPU (no GPU needed)
- Should complete in ~30 minutes

### If notebooks won't run:
```bash
pip install jupyter notebook
```

---

## 📖 Where to Find What

| What You Need | Where to Look |
|---------------|---------------|
| Theory & math | `00_theory_and_plan.ipynb` |
| Model definitions | `01_data_and_models.ipynb` |
| Training setup | `02_training_experiments.ipynb` |
| Loss landscapes | `03_loss_landscape_and_hessian.ipynb` |
| Full documentation | `README.md` |
| Implementation details | `IMPLEMENTATION_SUMMARY.md` |

---

## ⏱️ Time Budget

| Task | Time |
|------|------|
| Check setup | 1 min |
| Read theory | 5 min |
| Setup data/models | 2 min |
| Train models | 10 min |
| Analyze landscapes | 15 min |
| Review results | 7 min |
| **TOTAL** | **~30 min** |

---

## ✅ Success Checklist

After running all notebooks, you should have:

- [ ] 4 trained models with >95% test accuracy
- [ ] Training curve plots
- [ ] 1D interpolation showing smooth loss decrease
- [ ] 2D loss surface contours
- [ ] Hessian eigenvalue comparison table
- [ ] CSV file with comprehensive results
- [ ] Hypothesis test results

---

## 🎓 Key Takeaways

1. **Optimizers matter**: SGD and Adam find geometrically different solutions
2. **Architecture matters**: CNNs and MLPs have distinct curvature
3. **Smooth landscapes**: Modern networks have well-connected loss basins
4. **Flatness helps**: Lower curvature correlates with generalization

---

## 🆘 Need Help?

1. Check `README.md` for detailed documentation
2. Check `IMPLEMENTATION_SUMMARY.md` for technical details
3. Review `gpt_plan.txt` for the original plan
4. All code is well-commented in notebooks

---

**Ready? Run `python check_setup.py` to begin! 🚀**
