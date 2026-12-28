"""Write a small synthetic data set."""
import os

import cv2
import numpy as np

rng = np.random.default_rng(0)
os.makedirs('results', exist_ok=True)
for group, start in (('Controls', 100), ('UCL rupture', 200)):
    for kind in ('masked', 'unmasked'):
        os.makedirs(f'{group} - {kind}', exist_ok=True)
    for i in range(8):
        mask = np.zeros((420, 560), np.uint8)
        r = int(rng.integers(48, 70))
        cv2.rectangle(mask, (150, 210 - r // 2), (430, 210 + r // 2), 255, -1)
        cv2.ellipse(mask, (150, 210), (r, int(r * rng.uniform(0.9, 1.2))), 0, 0, 360, 255, -1)
        cv2.rectangle(mask, (400, 160), (440, 260), 255, -1)
        # this tilt puts the head on the left after rotation
        tilt = cv2.getRotationMatrix2D((280, 210), -float(rng.uniform(8, 14)), 1)
        mask = cv2.warpAffine(mask, tilt, (560, 420), flags=cv2.INTER_NEAREST)
        cv2.imwrite(f'{group} - masked/{start + i}.png', mask)
        cv2.imwrite(f'{group} - unmasked/{start + i}.png', mask // 2)
