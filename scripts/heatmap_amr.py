import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

os.makedirs("results", exist_ok=True)

def heatmap_presence(file, ylabel, out, figsize):
    df = pd.read_csv(file, sep="\t", dtype=str)

    # Noms des échantillons : S1, S2, ... (retire chemin et extension)
    df.index = df.iloc[:, 0].map(lambda p: os.path.basename(p).rsplit(".", 1)[0])
    df = df.iloc[:, 2:]                      # enlève #FILE et NUM_FOUND

    # "." = absent (0), sinon présent (1)
    mat = (df != ".").astype(int)

    # Gènes en lignes, échantillons en colonnes
    mat = mat.T
    mat = mat[mat.sum(axis=1) > 0]           # retire les gènes absents partout

    plt.figure(figsize=figsize)
    sns.heatmap(mat, cmap="Reds", vmin=0, vmax=1, cbar=False,
                linewidths=1, linecolor="white")
    plt.xlabel("Sample", fontsize=14)
    plt.ylabel(ylabel, fontsize=14)
    plt.yticks(rotation=0)
    plt.tight_layout()
    plt.savefig(out, dpi=300)
    plt.close()

heatmap_presence("amr_abricate_summary.tsv", "AMR Gene", "results/heatmap_AMR.png", (7, 5))
heatmap_presence("fv_abricate_summary.tsv", "Virulence Factor", "results/heatmap_VF.png", (7, 6))
