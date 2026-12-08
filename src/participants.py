import matplotlib.pyplot as plt

def participants(tam):
    user_count = tam['type'].value_counts()
    user_labels = [f"{types}\n{count} participants" for types, count in user_count.items()]

    plt.figure(figsize = (10, 8))
    plt.bar(
        user_count.index,
        user_count.values,
        tick_label = user_labels,
        width = 0.60,
        zorder = 5,
        color = ['#003049', '#D62828', "#F77F00"]
    )
    plt.tick_params(labelsize = 17)
    plt.grid(axis = 'y')
    plt.title('List of all participants who answered \n the TAM evaluation', fontsize = 30, fontweight = "bold", pad = 40)
    plt.tight_layout()
    plt.savefig("result/users_evaluation.png")

    print(user_count)