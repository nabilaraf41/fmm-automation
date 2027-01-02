"""Settings of every draft / pack recording for fmm.packvideo and fmm.packthumb (times in seconds of the 30 fps copy).
RAW = 30 fps copy of the recording (ffmpeg -vf fps=30 -crf 14 -g 15), else every cut takes minutes. SRC = made from it by "clean"."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RZ, PK = ROOT / "assets" / "cards" / "rz", ROOT / "output" / "packs"
Y, W_, R = (255, 225, 0), (255, 255, 255), (255, 60, 60)

# --- Winter Wonders Draft D, 110 drafts, no Hyypia (28 Dec)
CARD_D = {"B": RZ / "f30925134.png", "G": RZ / "f24056308.png", "H": RZ / "f30925138.png"}
PULLS_D = "BGGBGG"                                        # in the order they came: draft 20, 40, 60, 90, 90, 100
CROP_D = {"menu": (400, 130, 980, 526), "mid": (127, 0, 1828, 982), "cards": (232, 92, 620, 333), "top": (232, 118, 480, 258), "page": (60, 30, 1000, 537)}  # x y w h, all 1.862:1
# src start, src end, speed, crop, ATB clip, clip start, voice, drafts opened, pulls shown, length (last frame holds), captions
SHORT_D = [
    (1.0, 5.0, 1, "menu", "need", 2.55, 1, 0, 0, 4.1, [("I HAVE 100 DRAFTS", 0, 2.1), ("AND I NEED HYYPIÄ!", 2.1, 4.1)]),
    (9.6, 11.0, 1.2, "mid", "last", 0.0, 0, 10, 0, 0, []), (11.4, 12.9, 1.1, "cards", "last", 0.7, 0, 10, 0, 0, []),
    (19.8, 21.9, 1.3, "mid", "two", 0.0, 0, 20, 0, 0, []), (22.4, 24.6, 1, "top", "p_044", 2.9, 1, 20, 1, 0, [("BAINES 123! LET'S GO!", 0, 2.2)]),
    (31.0, 32.4, 1.1, "mid", "last", 0.0, 0, 30, 1, 0, []), (32.95, 34.1, 1, "cards", "last", 1.2, 0, 30, 1, 1.3, []),
    (39.6, 42.2, 1.1, "mid", "last", 0.2, 0, 40, 1, 0, []), (44.45, 45.1, 1, "page", "last", 0.4, 0, 40, 2, 2.0, []),
    (50.9, 51.8, 1, "mid", "degea", 0.0, 0, 50, 2, 0, []), (51.95, 52.5, 1, "cards", "nothing", 2.6, 1, 50, 2, 3.1, [("NOTHING...", 0, 1.3), ("ABSOLUTELY NOTHING!", 1.3, 3.1)]),
    (55.6, 56.75, 1, "mid", "degea", 0.6, 0, 60, 2, 0, []), (58.95, 59.6, 1, "page", "degea", 1.7, 0, 60, 3, 2.0, []),
    (66.4, 67.1, 1, "cards", "last", 0.0, 0, 70, 3, 1.3, []), (71.95, 72.7, 1, "cards", "last", 1.2, 0, 80, 3, 1.3, []),
    (75.9, 77.5, 1.2, "mid", "two", 0.0, 0, 90, 3, 0, []), (77.9, 79.2, 1, "cards", "two", 1.35, 1, 90, 5, 1.35, [("NO WAY!", 0, 2)]), (81.5, 82.7, 1, "page", "two", 2.7, 1, 90, 5, 2.25, [("TWO BIG ONES IN ONE PACK!", 0, 3)]),
    (89.4, 90.85, 1.1, "mid", "degea", 2.4, 0, 100, 5, 0, []), (91.5, 92.2, 1, "top", "degea", 4.05, 1, 100, 6, 1.75, [("DE GEA AGAIN?", 0, 2)]), (93.0, 94.0, 1, "page", "degea", 5.8, 1, 100, 6, 1.65, [("BRO, SERIOUSLY?", 0, 2)]),
    (96.6, 100.2, 1, "mid", "last", 2.6, 1, 100, 6, 0, [("LAST 10 DRAFTS...", 0, 2.0), ("COME ON, PLEASE!", 2.0, 3.6)]), (100.95, 102.0, 1, "cards", "need", .8, 0, 110, 6, 1.5, []),
    (103.0, 106.5, 1, "menu", "end", 1.95, 1, 110, 6, 4.1, [("110 DRAFTS", 0, 1.8), ("AND NO HYYPIÄ!", 1.8, 4.1)]),
]
A_D, B_D = 5.4, 102.3                                       # recording kept whole in the long video
LONG_D = [(22.4, "p_044", 2.9, 5.05, ["BAINES 123! LET'S GO!"]), (52.0, "nothing", 2.6, 5.8, ["NOTHING...", "ABSOLUTELY NOTHING!"]),
        (77.95, "two", 1.35, 5.0, ["NO WAY!", "TWO BIG ONES IN ONE PACK!"]), (91.5, "degea", 4.05, 7.5, ["DE GEA AGAIN?", "BRO, SERIOUSLY?"]),
        (96.3, "last", 2.6, 6.2, ["LAST 10 DRAFTS...", "COME ON, PLEASE!"])]
COUNT_D = [(A_D, 0, 0), (11.4, 10, 0), (22.4, 20, 1), (32.95, 30, 1), (42.9, 40, 2), (51.95, 50, 2), (56.9, 60, 3), (66.3, 70, 3),
         (71.9, 80, 3), (77.9, 90, 5), (91.4, 100, 6), (100.95, 110, 6)]

# --- Winter Wonders Draft C, 130 drafts, Shearer in the last opening (28 Dec)
CROP_C = {"menu": (400, 90, 1290, 693), "mid": (106, 5, 1848, 992), "cards": (215, 108, 620, 333), "top": (215, 128, 480, 258), "page": (60, 30, 1000, 537)}
SHORT_C = [
    # 28 Dec, owner: "too short, skipping too fast". Study: many-pack Shorts of 40-60 s had 3x the median of 25-40 s ones. Every row stays 1.2 s+, big pulls play in full
    (0.3, 2.3, 1, "menu", "need", 2.55, 1, 0, 0, 2.05, [("I HAVE 100 DRAFTS", 0, 3)]),
    (1.0, 2.6, 1, "menu", "last", 0.0, 0, 0, 0, 1.6, [("CAN I GET SHEARER?", 0, 3)]),
    (7.4, 9.2, 1.1, "mid", "last", 0.6, 0, 10, 0, 0, []), (11.0, 12.1, 1, "cards", "last", 1.2, 0, 10, 0, 1.4, []),
    (17.6, 18.75, 1, "mid", "degea", 0.0, 0, 20, 0, 0, []), (18.95, 19.7, 1, "cards", "degea", 1.1, 0, 20, 0, 1.3, []),
    (26.6, 27.6, 1, "cards", "nothing", 2.6, 1, 30, 0, 3.1, [("NOTHING...", 0, 1.3), ("ABSOLUTELY NOTHING!", 1.3, 3.1)]),
    (35.2, 35.9, 1, "cards", "last", 0.0, 0, 40, 0, 1.2, []), (43.4, 44.2, 1, "cards", "last", 1.2, 0, 50, 0, 1.3, []),
    (46.5, 48.4, 1.2, "mid", "need", 0.6, 0, 50, 0, 0, []), (50.2, 54.7, 1.2, "mid", "degea", 0.0, 0, 50, 0, 0, []),
    (55.7, 57.0, 1, "cards", "last", 0.0, 0, 60, 1, 1.3, [("JAMES 122!", 0, 3)]), (58.0, 59.8, 1, "page", "last", 1.0, 0, 60, 1, 1.6, []),
    (71.4, 71.95, 1, "cards", "last", 0.0, 0, 70, 1, 1.1, []), (78.4, 79.2, 1, "cards", "degea", 0.4, 0, 80, 1, 1.2, []), (84.9, 85.4, 1, "cards", "degea", 1.6, 0, 90, 1, 1.1, []),
    (87.4, 88.4, 1, "mid", "last", 0.0, 0, 90, 1, 0, []), (90.2, 93.8, 1.3, "mid", "degea", 0.0, 0, 90, 1, 0, []),
    (94.95, 95.75, 1, "top", "p_042", 3.6, 1, 100, 2, 2.3, [("JAMES AGAIN?!", 0, 1.2), ("ARE YOU KIDDING ME?", 1.2, 3)]),
    (101.72, 101.95, 1, "cards", "last", 0.0, 0, 110, 2, 1.2, []), (107.7, 108.4, 1, "cards", "last", 1.2, 0, 120, 2, 1.3, []),
    (109.7, 113.45, 1, "mid", "last", 2.6, 1, 120, 2, 0, [("LAST 10 DRAFTS...", 0, 2.0), ("COME ON, PLEASE!", 2.0, 3.8)]),
    (114.8, 116.0, 1, "cards", "p_046", 2.1, 1, 130, 3, 1.35, [("NO WAY!", 0, 3)]),
    (116.4, 117.9, 1, "page", "p_044", 2.9, 1, 130, 3, 3.4, [("SHEARER 123!", 0, 1.4), ("IN THE LAST PACK!", 1.4, 4)]),
]
A_C, B_C = 0.3, 119.4
LONG_C = [(0.6, "last", 0.0, 2.5, ["CAN I GET SHEARER?"]), (26.8, "nothing", 2.6, 5.8, ["NOTHING...", "ABSOLUTELY NOTHING!"]), (55.9, "last", 0.0, 2.3, ["JAMES 122!"]),
          (94.9, "p_042", 3.6, 5.9, ["JAMES AGAIN?!", "ARE YOU KIDDING ME?"]), (109.9, "last", 2.6, 6.2, ["LAST 10 DRAFTS...", "COME ON, PLEASE!"]),
          (114.7, "p_046", 2.1, 3.6, ["NO WAY!"]), (116.3, "p_044", 2.9, 5.65, ["SHEARER 123!", "IN THE LAST PACK!"])]
COUNT_C = [(A_C, 0, 0), (10.4, 10, 0), (18.9, 20, 0), (26.4, 30, 0), (34.9, 40, 0), (42.9, 50, 0), (55.4, 60, 1), (71.3, 70, 1), (78.3, 80, 1), (84.8, 90, 1),
           (94.3, 100, 2), (101.6, 110, 2), (107.3, 120, 2), (114.4, 130, 3)]

# --- Stellar Capricorn, 70 drafts, Jose Sa in the last opening (28 Dec). Opens with the last pack, then goes back
CROP_S = CROP_C
SHORT_S = [
    (59.0, 62.4, 1, "mid", "last", 2.6, 1, 60, 0, 3.6, [("LAST 10 DRAFTS...", 0, 2.0), ("COME ON, PLEASE!", 2.0, 3.6)]),
    (0.4, 2.0, 1, "menu", "last", 0.0, 0, 0, 0, 1.8, [("60 DRAFTS EARLIER...", 0, 3)]),
    (12.2, 15.6, 1.1, "mid", "degea", 0.0, 0, 10, 0, 0, []), (16.2, 16.75, 1, "cards", "last", 0.4, 0, 10, 0, 1.5, []),
    (21.8, 23.9, 1.1, "mid", "last", 0.0, 0, 20, 0, 0, []), (24.6, 25.2, 1, "cards", "last", 1.2, 0, 20, 0, 1.4, []),
    (31.0, 32.6, 1.1, "mid", "degea", 0.0, 0, 30, 0, 0, []),
    (33.1, 33.6, 1, "cards", "nothing", 2.6, 1, 30, 0, 3.1, [("NOTHING...", 0, 1.3), ("ABSOLUTELY NOTHING!", 1.3, 3.1)]),
    (41.4, 43.1, 1.1, "mid", "need", 0.6, 0, 40, 0, 0, []), (43.7, 44.2, 1, "cards", "last", 1.2, 0, 40, 0, 1.3, []),
    (49.0, 52.2, 1.1, "mid", "degea", 0.0, 0, 50, 0, 0, []), (52.7, 52.85, 1, "cards", "degea", 5.8, 1, 50, 0, 2.0, [("121? BRO, SERIOUSLY?", 0, 3)]),
    (57.9, 58.1, 1, "cards", "last", 0.0, 0, 60, 0, 1.4, []),
    (60.6, 62.4, 1, "mid", "last", 0.4, 0, 60, 0, 1.8, [("THE LAST PACK...", 0, 3)]), (62.4, 66.0, 1, "mid", "degea", 0.0, 0, 60, 0, 3.6, []),
    (66.5, 67.4, 1, "cards", "01_shocked", 2.4, 1, 70, 1, 1.35, [("NO WAY!", 0, 3)]),
    (66.9, 67.5, 1, "top", "p_044", 2.9, 1, 70, 1, 3.4, [("JOSÉ SÁ 123!", 0, 1.4), ("IN THE LAST PACK!", 1.4, 4)]),
]

# --- Winter Sale Special Draft A, 39 drafts, pick 1 of 3 each time (28 Dec)
CROP_A = {"menu": (400, 80, 1290, 693), "mid": (140, 0, 1843, 990), "cards": (220, 95, 1200, 644), "pick": (380, 90, 1400, 752), "one": (592, 130, 960, 516)}
SHORT_A = [
    (0.0, 2.2, 1, "menu", "p_044", 2.9, 1, 0, 0, 2.2, [("39 DRAFTS", 0, 1), ("PICK 1 OF 3!", 1, 3)]),
    (8.4, 9.4, 1, "pick", "last", 0.0, 0, 1, 0, .7, []), (9.9, 10.1, 1, "pick", "degea", 0.0, 0, 1, 0, 2.5, [("NICO, KOUNDÉ OR McGEADY?", 0, 3)]), (12.4, 13.4, 1, "one", "last", 1.2, 0, 1, 0, 1.3, []),
    (25.1, 25.7, 1, "pick", "degea", 0.0, 0, 11, 0, 2.5, [("CHERKI, SUMMERVILLE OR...", 0, 3)]), (27.6, 28.4, 1, "one", "last", 0.0, 0, 11, 0, 1.2, []),
    (32.95, 33.4, 1, "pick", "degea", 1.0, 0, 11, 0, 2.5, [("CARRERAS, DE PAUL OR PAZ?", 0, 3)]), (35.4, 35.6, 1, "one", "last", 1.2, 0, 11, 0, 1.2, []),
    (47.6, 48.2, 1, "pick", "last", 0.0, 0, 21, 0, 2.5, [("O'REILLY, CHERKI OR DE PAUL?", 0, 3)]),
    (63.4, 64.0, 1, "pick", "degea", 5.8, 1, 21, 0, 2.0, [("OWNED... OWNED... SERIOUSLY?", 0, 3)]),
    (86.0, 86.6, 1, "pick", "degea", 0.0, 0, 31, 0, 2.5, [("GÜLER, CUBARSÍ OR NESTA?", 0, 3)]), (89.9, 90.3, 1, "one", "last", 0.0, 0, 31, 0, 1.2, []),
    (102.8, 103.3, 1, "pick", "degea", 1.0, 0, 31, 0, 2.5, [("PUBILL, YORO OR SCALVINI?", 0, 3)]),
    (117.0, 117.3, 1, "pick", "last", 0.1, 0, 31, 0, 2.5, [("ADEYEMI, MERINO OR ELIA?", 0, 3)]),
    (122.6, 124.3, 1, "mid", "last", 4.5, 1, 31, 0, 1.8, [("COME ON, PLEASE!", 0, 3)]),
    (129.3, 131.9, 1, "pick", "degea", 0.0, 0, 39, 0, 0, [("122...", 0, 1.1), ("122... AGAIN?", 1.1, 3)]),
    (132.2, 133.4, 1, "pick", "last", 0.0, 0, 39, 0, 2.7, [("VITINHA, DEBAST OR WOOD?", 0, 3)]),
    (137.4, 137.9, 1, "one", "nothing", 0.0, 0, 39, 0, 2.4, [("I TOOK DEBAST. YOU?", 0, 3)]),
]

# the two recordings without a long video of their own: only used in "all"
A_S, B_S = 0.3, 68.8
LONG_S = [(0.6, "last", 0.0, 2.5, ["CAN I GET VIDIĆ?"]), (33.2, "nothing", 2.6, 5.8, ["NOTHING...", "ABSOLUTELY NOTHING!"]), (52.7, "degea", 5.8, 7.5, ["121? BRO, SERIOUSLY?"]),
          (59.2, "last", 2.6, 6.2, ["LAST 10 DRAFTS...", "COME ON, PLEASE!"]), (65.55, "01_shocked", 2.4, 3.85, ["NO WAY!"]), (67.05, "p_044", 2.9, 4.65, ["JOSÉ SÁ 123!"])]
COUNT_S = [(A_S, 0, 0), (15.7, 10, 0), (24.1, 20, 0), (32.8, 30, 0), (43.0, 40, 0), (51.9, 50, 0), (57.7, 60, 0), (65.7, 70, 1)]
A_A, B_A = 0.2, 139.7
LONG_A = [(0.4, "last", 0.0, 2.5, ["39 DRAFTS", "PICK 1 OF 3!"]), (8.4, "degea", 0.0, 2.5, ["WHO WOULD YOU TAKE?"]), (63.2, "degea", 5.8, 7.5, ["OWNED... SERIOUSLY?"]),
          (86.0, "last", 0.0, 2.5, ["GÜLER, CUBARSÍ OR NESTA?"]), (122.4, "last", 4.5, 6.2, ["COME ON, PLEASE!"]), (131.8, "last", 0.0, 2.5, ["VITINHA, DEBAST OR WOOD?"]),
          (137.2, "nothing", 0.0, 2.4, ["I TOOK DEBAST. YOU?"])]
COUNT_A = [(A_A, 0, 0), (6.0, 1, 0), (18.0, 11, 0), (42.0, 21, 0), (80.0, 31, 0), (128.0, 39, 0), (136.8, 39, 1)]

# --- Winter Wonders Draft E, 230 drafts, 4x Remy + De Jong, no Cech (31 Dec). Copies on C: (E: is full), 1920 wide
CP = Path("C:/Users/Admin/fmm_packs")
CROP_E = {"menu": (336, 20, 1564, 840), "mid": (152, 0, 1616, 868), "cards": (190, 100, 620, 333), "top": (190, 120, 480, 258), "page": (60, 20, 1000, 537), "walk": (220, 30, 1480, 795)}
SHORT_E = [
    (0.2, 2.3, 1, "menu", "p_044", 2.9, 1, 0, 0, 2.7, [("230 DRAFTS", 0, 1.1), ("FOR ČECH 124!", 1.1, 3)]),
    (5.4, 6.8, 1, "mid", "last", 0.0, 0, 0, 0, 0, []), (7.9, 8.4, 1, "cards", "last", 1.2, 0, 10, 0, 1.3, []),
    (18.2, 21.2, 1.1, "mid", "degea", 0.0, 0, 20, 0, 0, []), (23.0, 24.2, 1, "top", "p_046", 2.1, 1, 30, 1, 1.35, [("NO WAY!", 0, 3)]), (25.0, 26.0, 1, "page", "last", 0.4, 0, 30, 1, 1.6, [("RÉMY 122!", 0, 3)]),
    (34.9, 35.4, 1, "cards", "last", 1.2, 0, 40, 1, 1.2, []), (43.0, 43.3, 1, "cards", "nothing", 2.6, 1, 50, 1, 3.1, [("NOTHING...", 0, 1.3), ("ABSOLUTELY NOTHING!", 1.3, 3.1)]),
    (70.2, 70.6, 1, "cards", "degea", 1.1, 0, 90, 1, 1.3, []),
    (73.0, 74.2, 1, "mid", "last", 0.0, 0, 90, 1, 0, []), (76.4, 77.9, 1, "mid", "last", 0.6, 0, 90, 1, 0, []), (79.6, 80.25, 1, "top", "degea", 5.8, 1, 100, 2, 1.65, [("RÉMY AGAIN?", 0, 2)]),
    (82.6, 84.0, 1, "mid", "degea", 0.0, 0, 100, 2, 0, []), (91.6, 97.9, 1.3, "walk", "last", 0.0, 0, 100, 2, 0, [("WAIT... BARCELONA?", 2.7, 4.8)]), (98.2, 100.7, 1, "walk", "p_044", 2.9, 1, 110, 3, 2.75, [("DE JONG 123!", 0, 1.3), ("LET'S GO!", 1.3, 3)]),
    (120.0, 120.4, 1, "cards", "last", 0.0, 0, 140, 3, 1.2, []), (139.4, 139.7, 1, "cards", "last", 1.2, 0, 170, 3, 1.2, []),
    (145.6, 147.1, 1, "mid", "degea", 0.6, 0, 170, 3, 0, []), (148.6, 148.9, 1, "top", "p_042", 3.6, 1, 180, 4, 2.3, [("RÉMY AGAIN?!", 0, 1.2), ("ARE YOU KIDDING ME?", 1.2, 3)]),
    (165.9, 166.1, 1, "cards", "last", 0.0, 0, 210, 4, 1.2, []),
    (172.6, 176.2, 1, "mid", "last", 2.6, 1, 220, 4, 0, [("LAST 10 DRAFTS...", 0, 2.0), ("COME ON, PLEASE!", 2.0, 3.6)]),
    (177.0, 177.5, 1, "top", "01_shocked", 2.4, 1, 230, 5, 1.35, [("RÉMY... NO WAY!", 0, 3)]),
    (178.2, 181.0, 1, "menu", "nothing", 0.0, 0, 230, 5, 2.8, [("230 DRAFTS...", 0, 1.3), ("AND NO ČECH!", 1.3, 3)]),
]
A_E, B_E = 0.2, 181.0
LONG_E = [(23.0, "p_046", 2.1, 3.6, ["RÉMY 122! NO WAY!"]), (56.6, "nothing", 2.6, 5.8, ["NOTHING...", "ABSOLUTELY NOTHING!"]), (80.0, "degea", 5.8, 7.5, ["RÉMY AGAIN? SERIOUSLY?"]),
          (98.2, "p_044", 2.9, 5.65, ["DE JONG 123!", "LET'S GO!"]), (148.5, "p_042", 3.6, 5.9, ["RÉMY AGAIN?!", "ARE YOU KIDDING ME?"]), (172.6, "last", 2.6, 6.2, ["LAST 10 DRAFTS...", "COME ON, PLEASE!"]),
          (177.0, "01_shocked", 2.4, 3.85, ["RÉMY... NO WAY!"])]
COUNT_E = [(A_E, 0, 0), (7.2, 10, 0), (14.4, 20, 0), (22.2, 30, 1), (34.2, 40, 1), (42.2, 50, 1), (51.0, 60, 1), (56.4, 70, 1), (63.4, 80, 1), (69.6, 90, 1), (79.0, 100, 2), (87.2, 110, 3),
           (108.8, 120, 3), (113.6, 130, 3), (120.0, 140, 3), (125.8, 150, 3), (132.2, 160, 3), (139.4, 170, 3), (148.2, 180, 4), (153.9, 190, 4), (160.2, 200, 4), (165.8, 210, 4), (171.4, 220, 4), (177.0, 230, 5)]

# --- Winter Wonders Draft F, 190 drafts: Hauge, Kolo Toure, Theo Hernandez 124 in the last ten (31 Dec)
SHORT_F = [
    (0.2, 1.9, 1, "menu", "last", 4.5, 1, 0, 0, 2.0, [("190 DRAFTS", 0, .8), ("THEO 124, PLEASE!", .8, 2)]),
    (6.9, 7.3, 1, "cards", "last", 0.0, 0, 10, 0, 1.3, []), (19.9, 20.3, 1, "cards", "degea", 0.0, 0, 30, 0, 1.2, []),
    (37.9, 38.3, 1, "cards", "nothing", 2.6, 1, 60, 0, 3.1, [("NOTHING...", 0, 1.3), ("ABSOLUTELY NOTHING!", 1.3, 3.1)]),
    (41.0, 41.8, 1, "mid", "last", 0.0, 0, 60, 0, 0, []), (44.4, 50.4, 1.4, "walk", "last", 0.6, 0, 60, 0, 0, [("WAIT... NORWAY?", .2, 1.6)]),
    (50.7, 52.5, 1, "walk", "p_046", 2.1, 1, 70, 1, 2.0, [("HAUGE 122!", 0, 1), ("NO WAY!", 1, 2)]),
    (63.3, 63.6, 1, "cards", "last", 1.2, 0, 90, 1, 1.2, []), (73.4, 73.8, 1, "cards", "degea", 0.6, 0, 110, 1, 1.2, []),
    (77.9, 84.2, 1.4, "walk", "last", 0.0, 0, 110, 1, 0, [("CENTRE BACK?", 1.3, 2.6), ("WHO IS THIS?!", 2.8, 4.5)]),
    (84.6, 86.9, 1, "walk", "two", 1.35, 1, 120, 2, 2.3, [("KOLO TOURÉ 123!", 0, 2.3)]),
    (106.8, 107.1, 1, "cards", "last", 1.2, 0, 150, 2, 1.2, []), (113.35, 113.6, 1, "cards", "degea", 1.1, 0, 160, 2, 1.2, []), (118.8, 119.2, 1, "cards", "last", 0.0, 0, 170, 2, 1.2, []),
    (125.1, 128.6, 1, "mid", "last", 2.6, 1, 180, 2, 0, [("LAST 10 DRAFTS...", 0, 2.0), ("COME ON, PLEASE!", 2.0, 3.5)]),
    (130.2, 136.7, 1.25, "walk", "degea", 0.0, 0, 180, 2, 0, [("FRANCE...", .3, 1.4), ("LEFT BACK?!", 1.7, 2.8), ("IT'S HIM!!!", 3.0, 5.2)]),
    (136.9, 139.7, 1, "walk", "p_044", 2.9, 1, 190, 3, 2.75, [("THEO 124!!!", 0, 1.3), ("LET'S GO!", 1.3, 3)]),
    (141.9, 142.8, 1, "cards", "last", 0.4, 0, 190, 3, 2.0, [("190 DRAFTS...", 0, .9), ("WORTH IT?", .9, 2)]),
]
A_F, B_F = 0.2, 144.0
LONG_F = [(37.8, "nothing", 2.6, 5.8, ["NOTHING...", "ABSOLUTELY NOTHING!"]), (50.7, "p_046", 2.1, 3.6, ["HAUGE 122! NO WAY!"]), (84.6, "two", 1.35, 2.7, ["KOLO TOURÉ 123!"]),
          (125.1, "last", 2.6, 6.2, ["LAST 10 DRAFTS...", "COME ON, PLEASE!"]), (136.9, "p_044", 2.9, 5.65, ["THEO 124!!!", "LET'S GO!"])]
COUNT_F = [(A_F, 0, 0), (6.8, 10, 0), (14.4, 20, 0), (19.8, 30, 0), (25.8, 40, 0), (31.8, 50, 0), (37.8, 60, 0), (50.7, 70, 1), (58.4, 80, 1), (63.2, 90, 1), (68.5, 100, 1), (73.3, 110, 1), (84.6, 120, 2),
           (96.0, 130, 2), (101.0, 140, 2), (106.8, 150, 2), (113.2, 160, 2), (118.8, 170, 2), (124.4, 180, 2), (136.9, 190, 3)]

# Winter Sale Special Draft B, 140 drafts (31 Dec): Shevchenko 123 at 40, Lampard 123 at 110, limit reached, no 124
CROP_B = {"menu": (400, 20, 1760, 945), "mid": (178, 0, 1858, 998), "cards": (219, 63, 715, 384), "top": (219, 138, 553, 297), "page": (69, 23, 1153, 619), "walk": (254, 35, 1706, 916)}
SHORT_B = [
    (0.2, 1.9, 1, "menu", "last", 4.5, 1, 0, 0, 2.0, [("140 DRAFTS", 0, .8), ("PELÉ 124, PLEASE!", .8, 2)]),
    (8.7, 9.1, 1, "cards", "last", 0.0, 0, 10, 0, 1.3, []), (19.4, 19.8, 1, "cards", "degea", 0.0, 0, 20, 0, 1.2, []), (25.4, 25.8, 1, "cards", "last", 0.6, 0, 30, 0, 1.2, []),
    (28.4, 31.9, 1, "walk", "last", 0.0, 0, 30, 0, 3.6, [("UKRAINE?!", 1.6, 3.6)]),
    (34.3, 35.3, 1, "cards", "p_046", 2.1, 1, 40, 1, 2.4, [("SHEVCHENKO 123!", 0, 1.2), ("NO WAY!", 1.2, 2.4)]), (36.4, 37.0, 1, "page", "last", 0.0, 0, 40, 1, 1.6, []),
    (45.4, 45.8, 1, "cards", "degea", 0.0, 0, 50, 1, 1.2, []),
    (51.4, 51.8, 1, "cards", "nothing", 2.6, 1, 60, 1, 3.1, [("NOTHING...", 0, 1.3), ("ABSOLUTELY NOTHING!", 1.3, 3.1)]),
    (63.2, 63.6, 1, "cards", "last", 1.2, 0, 80, 1, 1.2, []), (68.4, 68.8, 1, "cards", "last", 0.3, 0, 90, 1, 1.2, []), (74.5, 74.8, 1, "cards", "degea", 0.6, 0, 100, 1, 1.2, []),
    (78.0, 87.1, 1.35, "walk", "last", 0.0, 0, 100, 1, 0, [("ENGLAND...", 2.2, 3.4), ("AN ICON?!", 4.4, 6.7)]),
    (87.3, 89.8, 1, "walk", "p_044", 2.9, 1, 110, 2, 2.75, [("LAMPARD 123!", 0, 1.3), ("LET'S GO!", 1.3, 3)]),
    (98.3, 98.7, 1, "cards", "last", 1.2, 0, 120, 2, 1.2, []), (103.6, 103.75, 1, "cards", "degea", 1.1, 0, 130, 2, 1.2, []),
    (111.3, 111.7, 1, "cards", "degea", 5.8, 1, 140, 2, 1.7, [("NO PELÉ...", 0, 1.7)]),
    (113.2, 114.2, 1, "mid", "last", 0.4, 0, 140, 2, 2.4, [("LIMIT REACHED!", 0, 1.1), ("WORTH IT?", 1.1, 2.4)]),
]
A_B, B_B = 0.2, 114.6
LONG_B = [(34.3, "p_046", 2.1, 3.6, ["SHEVCHENKO 123! NO WAY!"]), (51.4, "nothing", 2.6, 5.8, ["NOTHING...", "ABSOLUTELY NOTHING!"]), (87.3, "p_044", 2.9, 5.65, ["LAMPARD 123!", "LET'S GO!"]),
          (105.6, "last", 2.6, 6.2, ["LAST 10 DRAFTS...", "COME ON, PLEASE!"]), (111.3, "degea", 5.8, 7.5, ["NO PELÉ?! SERIOUSLY?"])]
COUNT_B = [(A_B, 0, 0), (8.0, 10, 0), (19.0, 20, 0), (25.0, 30, 0), (33.6, 40, 1), (45.0, 50, 1), (51.0, 60, 1), (57.0, 70, 1), (62.8, 80, 1), (68.0, 90, 1), (74.0, 100, 1), (87.0, 110, 2),
           (98.0, 120, 2), (103.7, 130, 2), (111.0, 140, 2)]

# --- 2 Jan: reward boards ("each reward can only be claimed once", every claim costs more). The counter shows FC Points spent (TOTAL=0).
JN = Path("D:/FMM Data/fmm_packs/jan2")
CROP_J = {"menu": (189, 0, 1836, 986), "board": (722, 150, 1490, 800), "item": (620, 60, 1080, 580), "page": (680, 90, 1040, 558), "walk": (250, 60, 1706, 916)}
CROP_R = {"menu": (174, 0, 1839, 988), "board": (500, 40, 1676, 900), "item": (640, 100, 1000, 537), "page": (620, 100, 1030, 553), "pick": (200, 0, 1839, 988)}


def _claims(rows, last="last"):
    """(start of the item, points spent so far, got[, captions]) -> short rows of 1.25 s, quiet ATB faces in turn."""
    face = [("last", 0.0), ("degea", 0.0), ("last", .9), ("degea", 1.2), ("nothing", 0.0), ("degea", 2.2)]
    return [(t, t + .6, 1, c, *face[i % 6], 0, n, 0, 1.25, caps) for i, (t, c, n, caps) in enumerate(rows)]


SHORT_JH = [
    (65.3, 65.7, 1, "board", "p_042", 3.6, 1, 16650, 0, 2.3, [("7,400 FOR ONE CLAIM?!", 0, 1.1), ("ARE YOU KIDDING ME?!", 1.1, 2.3)]),
    (0.3, 1.7, 1, "walk", "last", 0.3, 0, 0, 0, 2.0, [("THE FIRST ONE IS FREE...", 0, 2)]),
    *_claims([(4.3, "item", 0, [("FREE", 0, 1.25)]), (11.5, "item", 50, []), (17.8, "item", 150, []), (22.5, "item", 450, [("120-124 PACK!", 0, 1.25)])]),
    (28.2, 29.3, 1, "walk", "two", 0.0, 0, 450, 0, 1.3, [("ENGLAND...", 0, 1.3)]), (29.5, 30.3, 1, "page", "degea", 5.8, 1, 450, 0, 1.7, [("TONEY 120...", 0, .8), ("BRO, SERIOUSLY?", .8, 1.7)]),
    *_claims([(33.7, "item", 950, []), (38.3, "item", 1750, []), (43.0, "item", 3050, []), (48.9, "item", 5050, [("5,000 ALREADY?!", 0, 1.25)])]),
    (50.8, 51.5, 1, "board", "last", 0.9, 0, 5050, 0, 1.6, [("2,800 FOR THE NEXT ONE", 0, 1.6)]), *_claims([(53.5, "item", 7850, []), (58.3, "item", 11650, []), (63.3, "item", 16650, [])]),
    (65.3, 65.7, 1, "board", "last", 4.5, 1, 16650, 0, 2.0, [("LAST ONE: 7,400", 0, .9), ("COME ON, PLEASE!", .9, 2)]),
    (74.6, 81.0, 1.15, "walk", "two", 0.0, 0, 24050, 0, 0, [("SLOVAKIA...", .2, 1.5), ("CM...", 1.9, 2.8), ("A HERO!", 3.1, 4.3)]),
    (81.1, 81.65, 1, "walk", "p_044", 2.9, 1, 24050, 1, 2.75, [("HAMŠÍK 124!", 0, 1.3), ("LET'S GO!", 1.3, 3)]),
    (84.0, 85.2, 1, "board", "last", 0.3, 0, 24050, 1, 2.6, [("24,050 FC POINTS", 0, 1.3), ("WORTH IT?", 1.3, 2.6)]),
]
SHORT_JV = [
    (101.9, 102.6, 1, "board", "p_046", 2.1, 1, 24050, 0, 1.5, [("EVERYTHING CLAIMED!", 0, 1.5)]),
    (0.2, 1.3, 1, "walk", "last", 0.3, 0, 0, 0, 2.0, [("HOW MUCH FOR VARANE 124?", 0, 2)]),
    *_claims([(4.1, "item", 0, [("FREE", 0, 1.25)]), (10.1, "item", 50, [("120-124 PACK!", 0, 1.25)])]),
    (15.75, 16.3, 1, "page", "nothing", 2.6, 1, 50, 0, 3.1, [("DALOT 120...", 0, 1.3), ("ABSOLUTELY NOTHING!", 1.3, 3.1)]),
    *_claims([(22.1, "item", 150, []), (29.4, "item", 450, []), (38.1, "item", 950, []), (46.7, "item", 1750, []), (51.5, "item", 3050, [])]),
    (53.6, 53.9, 1, "board", "last", 0.9, 0, 3050, 0, 1.5, [("NEXT ONE: 2,000", 0, 1.5)]), *_claims([(57.3, "item", 5050, []), (63.5, "item", 7850, []), (70.1, "item", 11650, []), (76.1, "item", 16650, [])]),
    (78.4, 79.9, 1, "board", "p_042", 3.6, 1, 16650, 0, 2.3, [("7,400 FOR THE LAST ONE", 0, 1.1), ("ARE YOU KIDDING ME?!", 1.1, 2.3)]),
    (82.6, 83.7, 1, "menu", "last", 1.0, 0, 16650, 0, 1.1, []),
    (90.1, 96.65, 1.15, "walk", "two", 0.0, 0, 24050, 0, 0, [("FRANCE...", .2, 1.5), ("CB...", 1.9, 2.8), ("AN ICON!", 3.1, 4.3)]),
    (96.8, 99.5, 1, "walk", "p_044", 2.9, 1, 24050, 1, 2.75, [("VARANE 124!", 0, 1.3), ("LET'S GO!", 1.3, 3)]),
    (102.0, 102.7, 1, "board", "last", 0.3, 0, 24050, 1, 2.6, [("24,050 FC POINTS", 0, 1.3), ("WORTH IT?", 1.3, 2.6)]),
]
SHORT_JR = [
    (127.4, 129.0, 1, "pick", "two", 1.35, 1, 32000, 0, 1.9, [("32,000 FC POINTS...", 0, .9), ("I OWN ALL 5?!", .9, 1.9)]),
    (0.2, 1.9, 1, "menu", "last", 0.3, 0, 0, 0, 2.0, [("PICK 1 FROM 5 LEGENDS", 0, 2)]),
    *_claims([(6.0, "item", 0, [("FREE", 0, 1.25)]), (12.0, "item", 0, [("FREE AGAIN", 0, 1.25)]), (20.0, "item", 50, []), (27.4, "item", 150, []), (33.5, "item", 350, [])]),
    (41.3, 42.0, 1, "menu", "p_046", 2.1, 1, 750, 0, 1.3, [("NO WAY!", 0, 1.3)]), *_claims([(45.1, "item", 750, []), (52.6, "item", 1500, []), (58.5, "item", 2600, []), (65.9, "item", 4200, []), (75.1, "item", 6400, [])]),
    (80.9, 81.6, 1, "item", "last", 0.9, 0, 9200, 0, 1.4, [("118-121 PLAYER", 0, 1.4)]), *_claims([(90.6, "item", 13000, []), (96.8, "item", 18000, []), (103.5, "item", 24000, [])]),
    (108.0, 108.25, 1, "board", "p_042", 3.6, 1, 24000, 0, 2.3, [("8,000 FOR THE LAST ONE", 0, 1.1), ("ARE YOU KIDDING ME?!", 1.1, 2.3)]),
    (111.6, 113.9, 1.1, "menu", "two", 0.0, 0, 32000, 0, 0, []),
    (126.9, 130.2, 1.1, "pick", "degea", 5.8, 1, 32000, 0, 3.0, [("OWNED. ALL 5.", 0, 1.5), ("WHO DO I TAKE AGAIN?", 1.5, 3)]),
    (130.35, 131.1, 1, "pick", "last", 0.3, 0, 32000, 0, 1.3, []),
    (132.9, 134.3, 1, "page", "p_044", 2.9, 1, 32000, 1, 2.75, [("RONALDINHO 124!", 0, 1.3), ("LET'S GO!", 1.3, 3)]),
    (136.0, 137.8, 1, "board", "last", 0.3, 0, 32000, 1, 2.6, [("32,000 FC POINTS", 0, 1.3), ("WORTH IT?", 1.3, 2.6)]),
]
LONG_JH = [(29.4, "degea", 5.8, 7.5, ["BRO, SERIOUSLY?"]), (65.3, "p_042", 3.6, 5.9, ["7,400 FC POINTS?!", "ARE YOU KIDDING ME?!"]), (81.1, "p_044", 2.9, 5.65, ["HAMŠÍK 124!", "LET'S GO!"])]
LONG_JV = [(15.8, "nothing", 2.6, 5.8, ["DALOT 120...", "ABSOLUTELY NOTHING!"]), (78.4, "last", 4.5, 6.4, ["LAST ONE: 7,400", "COME ON, PLEASE!"]), (96.8, "p_044", 2.9, 5.65, ["VARANE 124!", "LET'S GO!"])]
LONG_JR = [(41.6, "p_046", 2.1, 3.6, ["NO WAY!"]), (106.0, "p_042", 3.6, 5.9, ["8,000 FC POINTS?!", "ARE YOU KIDDING ME?!"]), (127.0, "degea", 5.8, 7.5, ["I OWN ALL 5?!"]), (132.8, "p_044", 2.9, 5.65, ["RONALDINHO 124!", "LET'S GO!"])]
COUNT_JH = [(0.0, 0, 0), (11.0, 50, 0), (17.4, 150, 0), (22.1, 450, 0), (33.2, 950, 0), (37.9, 1750, 0), (42.6, 3050, 0), (48.2, 5050, 0), (53.3, 7850, 0), (58.0, 11650, 0), (62.9, 16650, 0), (68.4, 24050, 0), (81.0, 24050, 1)]
COUNT_JV = [(0.0, 0, 0), (9.6, 50, 0), (21.6, 150, 0), (28.9, 450, 0), (37.5, 950, 0), (46.1, 1750, 0), (50.9, 3050, 0), (56.7, 5050, 0), (63.0, 7850, 0), (69.5, 11650, 0), (75.6, 16650, 0), (84.1, 24050, 0), (96.7, 24050, 1)]
COUNT_JR = [(0.0, 0, 0), (19.5, 50, 0), (26.9, 150, 0), (33.0, 350, 0), (44.5, 750, 0), (52.2, 1500, 0), (57.9, 2600, 0), (65.1, 4200, 0), (74.5, 6400, 0), (80.3, 9200, 0), (90.3, 13000, 0), (96.3, 18000, 0), (103.0, 24000, 0), (117.2, 32000, 0), (132.6, 32000, 1)]
_J = dict(CARD={"H": RZ / "f30925110.png", "V": RZ / "f30925144.png", "R": RZ / "f30922854.png"}, PULLS="", TOTAL=0, SILENT=True, LABEL="FC POINTS SPENT", STAMP=1.3, SUB=(600, "FC POINTS SPENT", 84), CROP=CROP_J, A=0.0,
          OPEN=("two", 1.35, 2.7, ["80,100 FC POINTS"]), CLOSE=("last", 0.0, 2.5, ["80,100 FC POINTS", "WORTH IT?"]))

# covers: big text, second text, card letters, card treatment (x = crossed out, ? = hidden)
_BIG = {"R": RZ / "f24056304.png", "S": RZ / "f30925130.png", "V": RZ / "f30924902.png", "J": RZ / "f24056110.png",
        "T": RZ / "24053844.png", "B": PK / "debast.png", "W": RZ / "f24055404.png"}
REC = {
    "d": dict(OUT=ROOT / "output" / "pack100", RAW=ROOT / "output" / "pack100" / "own30.mp4", SRC=ROOT / "output" / "pack100" / "own30s.mp4", CARD=CARD_D, PULLS=PULLS_D, WANT="H", CROP=CROP_D, SHORT=SHORT_D,
              LONG=LONG_D, COUNT=COUNT_D, A=A_D, B=B_D, TOTAL=100, STAMP=1.8, SUB=None, HEAD=[(len(SHORT_D) - 2, "100 DRAFTS FOR HYYPIÄ", W_), (99, "NO HYYPIÄ", R)],
              OPEN=("need", 2.4, 6.75, ["I HAVE 100 DRAFTS", "AND I NEED HYYPIÄ!"]), CLOSE=("end", 1.9, 6.2, ["110 DRAFTS", "AND NO HYYPIÄ!"]),
              COVER=("110 DRAFTS", "NO HYYPIÄ?!", "H", "x")),
    "c": dict(OUT=PK / "c", RAW=PK / "C30.mp4", SRC=PK / "C30s.mp4", CARD=_BIG, PULLS="RR", WANT="S", CROP=CROP_C, SHORT=SHORT_C, LONG=LONG_C, COUNT=COUNT_C, A=A_C, B=B_C, TOTAL=100,
              STAMP=1.2, SUB=(770, "BEST PULLS", 84), HEAD=[(18, "100 DRAFTS FOR SHEARER", W_), (len(SHORT_C) - 3, "OK... 30 MORE", R), (99, "SHEARER 123!", Y)],
              OPEN=("need", 2.4, 4.6, ["I HAVE 100 DRAFTS"]), CLOSE=("last", 0.0, 2.5, ["130 DRAFTS", "WORTH IT?"]),
              COVER=("130 DRAFTS", "THE LAST PACK?!", "S", "?")),
    "s": dict(OUT=PK / "s", RAW=PK / "S30.mp4", SRC=PK / "S30s.mp4", CARD=_BIG, PULLS="J", WANT="V", CROP=CROP_S, SHORT=SHORT_S, LONG=LONG_S, COUNT=COUNT_S, A=A_S, B=B_S, TOTAL=70, STAMP=1.2, SUB=(690, "BEST PULLS", 84),
              HEAD=[(len(SHORT_S) - 3, "70 DRAFTS FOR VIDIĆ", W_), (99, "JOSÉ SÁ 123!", Y)],
              COVER=("70 DRAFTS", "ONE GOOD CARD?!", "J", "?")),
    "a": dict(OUT=PK / "a", RAW=PK / "A30.mp4", SRC=PK / "A30s.mp4", CARD=_BIG, PULLS="", WANT="", CROP=CROP_A, SHORT=SHORT_A, LONG=LONG_A, COUNT=COUNT_A, A=A_A, B=B_A, TOTAL=39, STAMP=.2, SUB=(540, "WHO WOULD YOU TAKE?", 100),
              HEAD=[(99, "WINTER SALE DRAFT", W_)],
              COVER=("PICK ONE", "WHO DO YOU TAKE?", "TWB", "")),
    "e": dict(OUT=CP / "e", RAW=CP / "E30.mp4", SRC=CP / "E30s.mp4", CARD={"R": RZ / "f30925140.png", "J": RZ / "f24056318.png", "H": RZ / "f30925104.png"}, PULLS="RRJRR", WANT="H", CROP=CROP_E, SHORT=SHORT_E,
              LONG=LONG_E, COUNT=COUNT_E, A=A_E, B=B_E, TOTAL=230, STAMP=1.3, SUB=None, HEAD=[(len(SHORT_E) - 2, "230 DRAFTS FOR ČECH", W_), (99, "NO ČECH", R)],
              OPEN=("p_044", 2.9, 5.65, ["230 DRAFTS", "FOR ČECH 124!"]), CLOSE=("last", 0.0, 2.5, ["230 DRAFTS", "WORTH IT?"]), COVER=("230 DRAFTS", "NO ČECH?!", "H", "x")),
    "f": dict(OUT=CP / "f", RAW=CP / "F30.mp4", SRC=CP / "F30s.mp4", CARD={"H": RZ / "f24056426.png", "K": RZ / "f30925136.png", "T": RZ / "f24056306.png"}, PULLS="HKT", WANT="", CROP={**CROP_E, "mid": (167, 0, 1586, 852)}, SHORT=SHORT_F,
              LONG=LONG_F, COUNT=COUNT_F, A=A_F, B=B_F, TOTAL=190, STAMP=1.0, SUB=(790, "GOAL: THEO 124", 62), HEAD=[(len(SHORT_F) - 3, "190 DRAFTS FOR THEO", W_), (99, "WE GOT HIM!", W_)],
              OPEN=("last", 4.5, 6.4, ["190 DRAFTS", "THEO 124, PLEASE!"]), CLOSE=("last", 0.0, 2.5, ["190 DRAFTS", "WORTH IT?"]), COVER=("190 DRAFTS", "GOT THEO!", "T", "")),
    "b": dict(OUT=CP / "b", RAW=CP / "B30.mp4", SRC=CP / "B30s.mp4", CARD={"S": RZ / "f30922818.png", "L": RZ / "f30924014.png", "P": RZ / "f30924048.png"}, PULLS="SL", WANT="P", CROP=CROP_B, SHORT=SHORT_B,
              LONG=LONG_B, COUNT=COUNT_B, A=A_B, B=B_B, TOTAL=140, STAMP=1.0, SUB=None, HEAD=[(len(SHORT_B) - 3, "140 DRAFTS FOR PELÉ", W_), (99, "NO PELÉ", R)],
              OPEN=("last", 4.5, 6.4, ["140 DRAFTS", "PELÉ 124, PLEASE!"]), CLOSE=("last", 0.0, 2.5, ["140 DRAFTS", "WORTH IT?"]), COVER=("140 DRAFTS", "NO PELÉ?!", "P", "x")),
    "jh": dict(_J, OUT=JN / "jh", RAW=JN / "J330.mp4", SRC=JN / "J3s.mp4", WANT="H", SHORT=SHORT_JH, LONG=LONG_JH, COUNT=COUNT_JH, B=85.0, HEAD=[(99, "CLAIMING EVERYTHING", W_)], COVER=("24,050", "FC POINTS?!", "H", "")),
    "jv": dict(_J, OUT=JN / "jv", RAW=JN / "J230.mp4", SRC=JN / "J2s.mp4", WANT="V", SHORT=SHORT_JV, LONG=LONG_JV, COUNT=COUNT_JV, B=102.7, HEAD=[(99, "THE PRICE OF VARANE", W_)], COVER=("24,050", "ON VARANE?!", "V", "")),
    "jr": dict(_J, OUT=JN / "jr", RAW=JN / "J130.mp4", SRC=JN / "J1s.mp4", WANT="R", SHORT=SHORT_JR, LONG=LONG_JR, COUNT=COUNT_JR, B=138.0, CROP=CROP_R, HEAD=[(99, "5 LEGENDS, PICK 1", W_)], COVER=("32,000", "I HAD HIM?!", "R", "")),
    "jall": dict(_J, OUT=JN / "jall", COVER=("80,100", "WORTH IT?!", "VRH", "")),
    "all": dict(OUT=PK / "all", TOTAL=349, CARD=_BIG, COVER=("349 DRAFTS", "WORTH IT?!", "JSR", "")),  # one long video of all four (owner 28 Dec: yes)
}
