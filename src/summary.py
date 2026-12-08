import numpy as np
import matplotlib.pyplot as plt

def summary(tam):
    pu_overall = np.sum(tam['pu-overall'])
    peou_overall = np.sum(tam['peou-overall'])
    atu_overall = np.sum(tam['atu-overall'])
    bi_overall = np.sum(tam['bi-overall'])

    tam_list = [
        'Perceived Usefulness\n(PU)',
        'Perceived Ease of Use\n(PEOU)',
        'Attitude Toward Using\n(ATU)',
        'Behavioral Intention\n(BI)',
    ]
    score = [pu_overall, peou_overall, atu_overall, bi_overall]
    tam_labels = [f"{label} \n {val} scores" for label, val in zip(tam_list, score)]

    x = range(len(tam_list))
    plt.figure(figsize = (13, 8))
    plt.bar(
        x,
        score,
        tick_label = tam_list,
        width = 0.60,
        zorder = 5,
        color = ['#003049', '#D62828', "#F77F00", '#FCBF49']
    )
    plt.xticks(x, tam_labels)
    plt.tick_params(labelsize = 17)
    plt.grid(axis = 'y')
    plt.title('TAM evaluation summary scores \n based on every last question of TAM', fontsize = 30, fontweight = "bold", pad = 40)
    plt.tight_layout()
    plt.savefig("result/summary_score.png")
