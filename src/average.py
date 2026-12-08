import numpy as np
import matplotlib.pyplot as plt

def average(tam):
    pu_avg = np.round(np.mean(tam.iloc[:, 2:7]) - 1, 2) * 25
    peou_avg = np.round(np.mean(tam.iloc[:, 8:13]) - 1, 2) * 25
    atu_avg = np.round(np.mean(tam.iloc[:, 14:19]) - 1, 2) * 25
    bi_avg = np.round(np.mean(tam.iloc[:, 20:24]) - 1, 2) * 25

    tam_list = [
        'Perceived Usefulness\n(PU)',
        'Perceived Ease of Use\n(PEOU)',
        'Attitude Toward Using\n(ATU)',
        'Behavioral Intention\n(BI)',
    ]
    score = [pu_avg, peou_avg, atu_avg, bi_avg]
    tam_labels = [f"{label} - {val:.1f}%" for label, val in zip(tam_list, score)]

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
    plt.ylim(0, 105)
    plt.yticks([20, 40, 60, 80, 100], ['20%', '40%', '60%', '80%', '100%'])
    plt.tick_params(labelsize = 17)
    plt.grid(axis = 'y')
    plt.title('TAM evaluation average scores', fontsize = 30, fontweight = "bold", pad = 40)
    plt.tight_layout()
    plt.savefig("result/average_score.png")
