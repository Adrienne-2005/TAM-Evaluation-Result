import pandas as pd
import numpy as np

def evaluation():
    tam = pd.read_csv('data/evaluation_tally.csv')

    pu_avg = np.round(np.mean(tam.iloc[:, 2:7]) - 1, 2) * 25
    peou_avg = np.round(np.mean(tam.iloc[:, 8:13]) - 1, 2) * 25
    atu_avg = np.round(np.mean(tam.iloc[:, 14:19]) - 1, 2) * 25
    bi_avg = np.round(np.mean(tam.iloc[:, 20:24]) - 1, 2) * 25

    pu_overall = np.sum(tam['pu-overall'])
    peou_overall = np.sum(tam['peou-overall'])
    atu_overall = np.sum(tam['atu-overall'])
    bi_overall = np.sum(tam['bi-overall'])

    print('AVERAGE SCORES')
    print("PU average:", pu_avg, "%")
    print("PEOU average:",peou_avg, "%")
    print("ATU average:", atu_avg, "%")
    print("BI average:", bi_avg, "%")
    print("")
    print('OVERALL SUMMARY SCORES (Not included the average in each sections)')
    print("PU overall:", pu_overall)
    print("PEOU overall:", peou_overall)
    print("ATU overall:", atu_overall)
    print("BI overall:", bi_overall)
    print("")

    return tam