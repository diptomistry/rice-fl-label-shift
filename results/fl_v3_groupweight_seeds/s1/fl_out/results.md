# Federated results

Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.

## Leave one client out (LOCO)

| held out | method | norm | model | weights | seed | BN at test time | standard | oracle | em | images / groups | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bd5 | fedavg | bn | mobilenetv2_100 | groups | 1 | global | 0.5069 [0.4502–0.5601] | 0.5162 [0.4599–0.5695] | 0.5075 [0.4552–0.5586] | 2664 / 329 | 72.501 |
| bd5 | fedavg | bn | mobilenetv2_100 | groups | 1 | adabn | 0.3479 [0.3058–0.3801] | 0.3778 [0.3306–0.4095] | 0.3406 [0.2992–0.3745] | 2664 / 329 | 72.501 |
| bd5 | fedbn | bn | mobilenetv2_100 | groups | 1 | client_avg | 0.4283 [0.3905–0.4548] | 0.4360 [0.3969–0.4641] | 0.2591 [0.2254–0.2871] | 2664 / 329 | 70.318 |
| bd5 | fedbn | bn | mobilenetv2_100 | groups | 1 | adabn | 0.2854 [0.2435–0.3157] | 0.3073 [0.2606–0.3408] | 0.2826 [0.2354–0.3176] | 2664 / 329 | 70.318 |
| bd5 | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 1 | imagenet | 0.3852 [0.3419–0.4338] | 0.3985 [0.3530–0.4517] | 0.3163 [0.2847–0.3519] | 2664 / 329 | 71.41 |
| bd5 | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 1 | adabn | 0.2254 [0.1910–0.2562] | 0.2495 [0.2132–0.2806] | 0.1538 [0.1267–0.1797] | 2664 / 329 | 71.41 |
| dhan_shomadhan | fedavg | bn | mobilenetv2_100 | groups | 1 | global | 0.3787 [0.3496–0.4082] | 0.4155 [0.3847–0.4433] | 0.3745 [0.3480–0.4018] | 884 / 749 | 72.501 |
| dhan_shomadhan | fedavg | bn | mobilenetv2_100 | groups | 1 | adabn | 0.3567 [0.3220–0.3907] | 0.3946 [0.3628–0.4251] | 0.3883 [0.3550–0.4202] | 884 / 749 | 72.501 |
| dhan_shomadhan | fedbn | bn | mobilenetv2_100 | groups | 1 | client_avg | 0.2786 [0.2513–0.3047] | 0.3252 [0.2946–0.3526] | 0.3283 [0.3024–0.3518] | 884 / 749 | 70.318 |
| dhan_shomadhan | fedbn | bn | mobilenetv2_100 | groups | 1 | adabn | 0.3425 [0.3091–0.3714] | 0.3672 [0.3354–0.3965] | 0.3685 [0.3364–0.3979] | 884 / 749 | 70.318 |
| dhan_shomadhan | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 1 | imagenet | 0.2757 [0.2501–0.2988] | 0.2861 [0.2603–0.3092] | 0.2941 [0.2688–0.3158] | 884 / 749 | 71.41 |
| dhan_shomadhan | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 1 | adabn | 0.2522 [0.2181–0.2837] | 0.3586 [0.3264–0.3922] | 0.1683 [0.1403–0.1966] | 884 / 749 | 71.41 |
| hasan_bf | fedavg | bn | mobilenetv2_100 | groups | 1 | global | 0.3000 [0.2579–0.3445] | 0.3361 [0.2945–0.3767] | 0.2243 [0.1848–0.2683] | 1130 / 198 | 72.501 |
| hasan_bf | fedavg | bn | mobilenetv2_100 | groups | 1 | adabn | 0.2432 [0.1976–0.2806] | 0.2787 [0.2310–0.3183] | 0.2341 [0.1896–0.2741] | 1130 / 198 | 72.501 |
| hasan_bf | fedbn | bn | mobilenetv2_100 | groups | 1 | client_avg | 0.2439 [0.1962–0.2878] | 0.2942 [0.2463–0.3415] | 0.1798 [0.1397–0.2202] | 1130 / 198 | 70.318 |
| hasan_bf | fedbn | bn | mobilenetv2_100 | groups | 1 | adabn | 0.2437 [0.1979–0.2890] | 0.2703 [0.2194–0.3151] | 0.2458 [0.2001–0.2900] | 1130 / 198 | 70.318 |
| hasan_bf | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 1 | imagenet | 0.3341 [0.2888–0.3692] | 0.3676 [0.3204–0.4057] | 0.3405 [0.2935–0.3756] | 1130 / 198 | 71.41 |
| hasan_bf | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 1 | adabn | 0.2030 [0.1627–0.2359] | 0.2076 [0.1660–0.2417] | 0.1447 [0.1105–0.1738] | 1130 / 198 | 71.41 |
| riceleafbd | fedavg | bn | mobilenetv2_100 | groups | 1 | global | 0.4986 [0.4669–0.5306] | 0.5315 [0.5004–0.5618] | 0.4918 [0.4576–0.5208] | 1427 / 919 | 72.501 |
| riceleafbd | fedavg | bn | mobilenetv2_100 | groups | 1 | adabn | 0.3756 [0.3338–0.4157] | 0.4716 [0.4273–0.5114] | 0.3675 [0.3248–0.4075] | 1427 / 919 | 72.501 |
| riceleafbd | fedbn | bn | mobilenetv2_100 | groups | 1 | client_avg | 0.5440 [0.4999–0.5844] | 0.5668 [0.5237–0.6051] | 0.5438 [0.4956–0.5894] | 1427 / 919 | 70.318 |
| riceleafbd | fedbn | bn | mobilenetv2_100 | groups | 1 | adabn | 0.3754 [0.3332–0.4140] | 0.4524 [0.4101–0.4902] | 0.3788 [0.3329–0.4237] | 1427 / 919 | 70.318 |
| riceleafbd | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 1 | imagenet | 0.5542 [0.5136–0.5861] | 0.6349 [0.5941–0.6693] | 0.5157 [0.4766–0.5473] | 1427 / 919 | 71.41 |
| riceleafbd | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 1 | adabn | 0.2662 [0.2342–0.2994] | 0.3071 [0.2738–0.3398] | 0.2145 [0.1876–0.2406] | 1427 / 919 | 71.41 |
| sethy | fedavg | bn | mobilenetv2_100 | groups | 1 | global | 0.4064 [0.3582–0.4520] | 0.4632 [0.4159–0.5034] | 0.3400 [0.2927–0.3888] | 4794 / 255 | 72.501 |
| sethy | fedavg | bn | mobilenetv2_100 | groups | 1 | adabn | 0.4207 [0.3785–0.4575] | 0.4652 [0.4225–0.5050] | 0.4162 [0.3764–0.4535] | 4794 / 255 | 72.501 |
| sethy | fedbn | bn | mobilenetv2_100 | groups | 1 | client_avg | 0.3712 [0.3281–0.4157] | 0.3956 [0.3499–0.4385] | 0.3212 [0.2785–0.3684] | 4794 / 255 | 70.318 |
| sethy | fedbn | bn | mobilenetv2_100 | groups | 1 | adabn | 0.4448 [0.4021–0.4873] | 0.4831 [0.4405–0.5239] | 0.4402 [0.3987–0.4799] | 4794 / 255 | 70.318 |
| sethy | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 1 | imagenet | 0.5174 [0.4637–0.5689] | 0.5398 [0.4820–0.5928] | 0.4921 [0.4321–0.5460] | 4794 / 255 | 71.41 |
| sethy | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 1 | adabn | 0.2592 [0.2244–0.2944] | 0.3431 [0.3022–0.3855] | 0.1754 [0.1451–0.2039] | 4794 / 255 | 71.41 |

Mean over held-out datasets, only for settings with at least two:

| method | norm | model | weights | seed | BN at test time | held-out sets | standard | oracle | em |
|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | mobilenetv2_100 | groups | 1 | global | 5 | 0.4181 | 0.4525 | 0.3876 |
| fedavg | bn | mobilenetv2_100 | groups | 1 | adabn | 5 | 0.3488 | 0.3976 | 0.3493 |
| fedbn | bn | mobilenetv2_100 | groups | 1 | client_avg | 5 | 0.3732 | 0.4035 | 0.3264 |
| fedbn | bn | mobilenetv2_100 | groups | 1 | adabn | 5 | 0.3384 | 0.3761 | 0.3432 |
| fedavg_frozenbn | bn | mobilenetv2_100 | groups | 1 | imagenet | 5 | 0.4133 | 0.4454 | 0.3917 |
| fedavg_frozenbn | bn | mobilenetv2_100 | groups | 1 | adabn | 5 | 0.2412 | 0.2932 | 0.1713 |
