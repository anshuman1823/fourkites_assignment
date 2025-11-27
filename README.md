# Loss Landscape Geometry & Optimization Dynamics

A comprehensive framework for analyzing neural network loss landscape geometry and its relationship to optimization dynamics, generalization, and architecture design.

## 📁 Project Structure

### Notebooks (Execute in Order)

1. **`00_theory_and_plan.ipynb`** - Theoretical Framework
   - Mathematical foundations (gradients, Hessian, eigenvalues)
   - Definitions of flat vs sharp minima
   - Relationships to optimization and generalization
   - Three testable hypotheses

2. **`01_data_and_models.ipynb`** - Data & Model Setup
   - MNIST dataset loading with PyTorch
   - SimpleMLP architecture (784→256→10)
   - SimpleCNN architecture (Conv layers + FC)
   - Training and evaluation utilities

3. **`02_training_experiments.ipynb`** - Core Experiments
   - 4 training runs: (MLP, CNN) × (SGD, Adam)
   - Training curves visualization
   - Model checkpoints and results saved

4. **`03_loss_landscape_and_hessian.ipynb`** - Geometric Analysis
   - 1D loss interpolation (initial → final weights)
   - 2D loss surface visualization
   - Hessian top eigenvalue estimation (sharpness)
   - Hypothesis testing and comprehensive analysis

## 🎯 Key Features

### Implemented Methods

✅ **Parameter Manipulation**
- Flatten/unflatten parameter vectors
- Linear interpolation in weight space
- Random direction generation and orthogonalization

✅ **Loss Landscape Visualization**
- 1D interpolation along optimization path
- 2D slices with contour plots
- Efficient evaluation on data subsets

✅ **Hessian Analysis**
- Hessian-vector product via automatic differentiation
- Power iteration for top eigenvalue estimation
- Quantitative sharpness metrics

✅ **Comparative Analysis**
- SGD vs Adam flatness comparison
- MLP vs CNN curvature differences
- Geometry-generalization correlation

## 🧪 Experimental Design

### Models
- **MLP**: 2-layer fully connected (784→256→10)
- **CNN**: 2 conv layers + 2 FC layers

### Optimizers
- **SGD**: lr=0.1, momentum=0.9
- **Adam**: lr=1e-3

### Dataset
- **MNIST**: 60k training, 10k test samples
- Normalized with mean=0.1307, std=0.3081

### Training
- 7 epochs per configuration
- Batch size: 128
- Cross-entropy loss

## 📊 Key Results

### Three Hypotheses Tested

**H1: SGD produces flatter minima than Adam**
- Measured via top Hessian eigenvalue λ_max
- Lower λ_max indicates flatter minimum

**H2: CNN has different curvature than MLP**
- Architecture affects landscape geometry
- Weight sharing vs fully connected structures

**H3: Smooth loss descent along interpolation**
- Linear paths show monotonic decrease
- No major optimization barriers

### Outputs Generated

All results saved in `saved_models/`:
- `*_checkpoint.pt` - Model states and training history
- `experiment_results.pkl` - Complete results dictionary
- `training_curves.png` - Accuracy plots
- `1d_interpolation.png` - Loss along linear paths
- `2d_landscapes.png` - Contour plots of loss surfaces
- `sharpness_analysis.png` - Eigenvalue comparisons
- `comprehensive_results.csv` - Summary table

## 🚀 How to Run

### Prerequisites
```bash
pip install torch torchvision numpy matplotlib pandas
```

### Execution Order
```bash
# 1. Review theory (read-only)
jupyter notebook 00_theory_and_plan.ipynb

# 2. Setup data and models (run all cells)
jupyter notebook 01_data_and_models.ipynb

# 3. Train models (~5-10 minutes)
jupyter notebook 02_training_experiments.ipynb

# 4. Analyze landscapes (~10-20 minutes for full analysis)
jupyter notebook 03_loss_landscape_and_hessian.ipynb
```

## 📈 Expected Runtime

- Notebook 01: < 1 minute (data download + model definition)
- Notebook 02: ~5-10 minutes (4 training runs, 7 epochs each)
- Notebook 03: ~10-20 minutes (landscape computation + Hessian estimation)

**Total**: ~20-30 minutes on CPU

## 🔬 Technical Details

### Computational Optimizations

1. **Subset Evaluation**: Use 1,000 test samples for landscape probing
2. **Batch Hessian**: Estimate using 256 samples (not full dataset)
3. **Grid Resolution**: 15×15 for 2D surfaces (225 evaluations)
4. **Selected Configs**: Full 2D analysis only for 2 configurations

### Mathematical Foundations

**Gradient**: $\nabla_\theta L(\theta) \in \mathbb{R}^d$

**Hessian**: $H(\theta) = \nabla^2_\theta L(\theta) \in \mathbb{R}^{d \times d}$

**Quadratic Approximation**: 
$$L(\theta) \approx L(\theta^*) + \frac{1}{2}(\theta-\theta^*)^T H(\theta^*)(\theta-\theta^*)$$

**Top Eigenvalue** (sharpness): $\lambda_{\max} = \max_i \lambda_i$

## 🎓 Key Insights

1. **Optimizer Impact**: SGD and Adam converge to geometrically different regions
2. **Architecture Matters**: CNNs and MLPs have distinct curvature profiles
3. **Smooth Paths**: Modern networks exhibit connected loss basins
4. **Flatness-Generalization**: Empirical correlation between low curvature and test accuracy

## ⚠️ Limitations

- Small dataset (MNIST) and models
- Single random seed (no statistical analysis)
- Approximate Hessian (mini-batch, top eigenvalue only)
- Limited landscape sampling (1D/2D slices)

## 🔮 Future Directions

- Larger models (ResNets, Transformers) and datasets (CIFAR, ImageNet)
- Full Hessian spectrum analysis
- Mode connectivity between independent solutions
- Multiple seeds with confidence intervals
- Advanced flatness metrics (PAC-Bayesian, filter-normalized)

## 📚 References

This implementation is inspired by research on:
- Loss landscape visualization (Li et al., 2018)
- Sharp vs flat minima (Hochreiter & Schmidhuber, 1997; Keskar et al., 2017)
- Mode connectivity (Garipov et al., 2018; Draxler et al., 2018)
- Implicit regularization of optimizers

## 👤 Author

FourKites Assignment - November 2025

## 📄 License

Educational/Research purposes
