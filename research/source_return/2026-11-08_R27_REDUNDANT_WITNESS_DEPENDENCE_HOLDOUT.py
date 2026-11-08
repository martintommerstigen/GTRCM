#!/usr/bin/env python3
"""R27 holdout: redundant pair witnesses, dependence, sharp-null p_max.
No production Core/transport writes. Python 3 standard library only.
"""
from itertools import product, combinations
from collections import Counter
from functools import lru_cache
import json
N = 8
ALPHA = 0.05

@lru_cache(None)
def fisher_p(complete):
    observed_sum = sum(complete)
    tail = sum(
        sum(sign * effect for sign, effect in zip(signs, complete)) >= observed_sum
        for signs in product((-1, 1), repeat=N)
    )
    return tail / (2**N)

@lru_cache(None)
def worst_completion_p(partial):
    missing = [i for i, v in enumerate(partial) if v is None]
    return max(
        fisher_p(tuple(
            completion[missing.index(i)] if i in missing else partial[i]
            for i in range(N)
        ))
        for completion in product((-1, 0, 1), repeat=len(missing))
    )

def p_for_missing(full, missing):
    return worst_completion_p(tuple(
        None if i in missing else full[i] for i in range(N)
    ))

def null_rejections(missing):
    return sum(
        p_for_missing(signs, missing) <= ALPHA
        for signs in product((-1, 1), repeat=N)
    )

def main():
    masks = list(combinations(range(N), 2))  # each sensor loses 2/8 pairs
    overlap_counts = Counter()
    positive_rejects = Counter()
    null_rejects = Counter()
    for fail_a in masks:
        for fail_b in masks:
            shared_fail = tuple(sorted(set(fail_a) & set(fail_b)))
            overlap = len(shared_fail)
            overlap_counts[overlap] += 1
            positive_rejects[overlap] += (p_for_missing((1,)*N, shared_fail) <= ALPHA)
            null_rejects[overlap] += null_rejections(shared_fail)
    assert len(masks)**2 == 784
    assert dict(overlap_counts) == {0: 420, 1: 336, 2: 28}
    assert dict(positive_rejects) == {0: 420, 1: 336, 2: 0}
    assert dict(null_rejects) == {0: 420*9, 1: 336*2, 2: 0}
    # Common-mode: same two missing blocks for both sensors.
    common_positive = sum(
        p_for_missing((1,)*N, fail) <= ALPHA for fail in masks
    )
    common_null = sum(null_rejections(fail) for fail in masks)
    assert common_positive == 0 and common_null == 0
    # Positive effect p-values as missing union coverage changes.
    p_by_missing = {str(m): p_for_missing((1,)*N, tuple(range(m)))
                    for m in (0,1,2)}
    assert p_by_missing == {'0': 1/256, '1': 9/256, '2': 37/256}
    result = {
        'question': 'Does two-sensor redundancy help with fixed 6/8 per-sensor coverage without a dependence assumption?',
        'blocks': N, 'alpha': ALPHA, 'masks_per_sensor': len(masks),
        'ordered_mask_pairs': len(masks)**2,
        'per_sensor_coverage': '6/8',
        'conditional_independent_uniform_masks': {
            'shared_failure_counts': dict(sorted(overlap_counts.items())),
            'positive_detection_count': sum(positive_rejects.values()),
            'positive_detection_denominator': 784,
            'sharp_null_false_rejection_count': sum(null_rejects.values()),
            'sharp_null_assignments': 784*256
        },
        'perfect_common_mode_masks': {
            'positive_detection_count': common_positive,
            'positive_detection_denominator': 28,
            'sharp_null_false_rejection_count': common_null,
            'sharp_null_assignments': 28*256
        },
        'p_max_positive_by_number_of_shared_failures': p_by_missing,
        'sharp_null_rejections_out_of_256_by_shared_failures': {
            str(m): null_rejections(tuple(range(m))) for m in (0,1,2)
        },
        'interpretation': 'Both witness channels have the same marginal 6/8 coverage. Independent conditional failure masks yield 756/784 detections; common-mode failures yield 0/28. No independence follows from redundancy alone.',
        'scope': 'Constructed paired binary outcomes, Fisher sharp null, no interference, no false positive witness values; missing whole pair witnesses only.'
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))

if __name__ == '__main__':
    main()