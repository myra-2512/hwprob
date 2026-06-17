import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sample_size = 50       
num_samples = 1000     
population_size = 10000

populations = {
    "Uniform": np.random.uniform(0, 100, population_size),
    "Exponential": np.random.exponential(scale=2, size=population_size),
    "Poisson": np.random.poisson(lam=5, size=population_size),
    "Gamma": np.random.gamma(shape=2, scale=2, size=population_size),
    "Chi-Square": np.random.chisquare(df=3, size=population_size)
}

fig, axes = plt.subplots(5, 2, figsize=(12, 20))
plt.subplots_adjust(hspace=0.4)

for i, (name, data) in enumerate(populations.items()):
    sns.histplot(data, kde=True, ax=axes[i, 0], color='skyblue')
    axes[i, 0].set_title(f"Original {name} Population")
    
    sample_means = [np.mean(np.random.choice(data, sample_size)) for _ in range(num_samples)]
    
    sns.histplot(sample_means, kde=True, ax=axes[i, 1], color='salmon')
    axes[i, 1].set_title(f"Distribution of Sample Means (CLT - {name})")

plt.tight_layout()
plt.show()
