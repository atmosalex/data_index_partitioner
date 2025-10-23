import numpy as np

def get_partioned_idx_combinations(frac_part1, n_rearrangements, len_dataset, seqlen_skip = 0):
    """
    returns indicies to split a time series into two parts (part 1 and part2)
    for n_rearrangements = 1, part 1 is at the start of the time series and part 2 follows
    for n_rearrangements = 2, we have the above case, plus the case where part 1 is at the end of the time series and part 2 preceeds
    for n_rearrangements > 2, we have the above case, plus further perturbations
        part 2 is always contiguous (useful for test data splitting), and part 1 will be split between the beginning and end of the time series
        the index at which part 1 is split is returned in idx0_part2_all for each rearrangement
        this is the starting index of part 2
    if seqlen_skip > 0, the starting index of each rearrangement will be moved forward in the original time series so as not to include these elements
    """
    idx_part1 = []
    idx_part2 = []
    idx0_part2_all = []
    len_usable = len_dataset - seqlen_skip
    n_part1 = int(frac_part1 * len_usable)
    n_part2 = len_usable - n_part1
    for idx in range(n_rearrangements):
        if n_rearrangements == 1:
            n_part1_before = n_part1 #partition 1 will preceed partition 2
        else:
            n_part1_before = idx * n_part1 // (n_rearrangements - 1)
        n_part1_after = n_part1 - n_part1_before
        idx0_part1 = seqlen_skip
        idx1_part1 = idx0_part1 + n_part1_before
        idx_range_part1before = range(idx0_part1, idx1_part1)


        idx0_part2 = idx1_part1
        idx1_part2 = idx0_part2 + n_part2
        idx_range_part2 = range(idx0_part2, idx1_part2)

        idx2_part1 = idx1_part2
        idx3_part1 = idx2_part1 + n_part1_after
        idx_range_part1after = range(idx2_part1, idx3_part1)

        idx_part1.append(sorted([i for i in idx_range_part1before] + [i for i in idx_range_part1after]))
        idx_part2.append(sorted([i for i in idx_range_part2]))
        idx0_part2_all.append(idx0_part2)
    idx_part1 = np.array(idx_part1)
    idx_part2 = np.array(idx_part2)
    idx0_part2_all = np.array(idx0_part2_all)
    if not len(idx_part1) or not len(idx_part2):
        print("error: could not partition indicies - not enough points")
    return idx_part1, idx_part2, idx0_part2_all