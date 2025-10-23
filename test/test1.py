import matplotlib.pyplot as plt

def test_plot(n):
    idx_tv_all, idx_test_all, idx0_test_all = get_partioned_idx_combinations(0.8, 5, n, seqlen_skip=0)
    for isplit in range(len(idx_tv_all)):
        tv_idx = idx_tv_all[isplit]
        test_idx = idx_test_all[isplit]
        plt.scatter(tv_idx, np.ones(tv_idx.size) + isplit*0.1,  marker='.', color='red')
        plt.scatter(test_idx, np.ones(test_idx.size) + isplit*0.1, marker='.', color='blue')
    plt.show()

if __name__ == "__main__":
    test_plot(100)