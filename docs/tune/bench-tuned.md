# docecho 基准测试报告

- 标签：`tuned`
- 样本数：62（公开 17 + 合成 45）
- 冷解析重复次数：1
- 机器：16 cores / 3.12.13 / nt

## 冷解析（速度）
| sample | kind | bytes | median_s | spread_s | chars | sections | tables |
| --- | --- | --- | --- | --- | --- | --- | --- |
| extra/audio/xt_long_zh.wav | audio | 887548 | 40.0691 | [37.7563, 40.0691, 82.993] | 546 | 1 | 0 |
| extra/video/xt_speech.mp4 | video | 52660 | 24.9128 | [22.5392, 24.9128, 35.0116] | 1082 | 1 | 0 |
| audio/zh_funasr_example.wav | audio | 177572 | 22.5893 | [20.1031, 22.5893, 88.7485] | 440 | 1 | 0 |
| extra/audio/xt_zh_mp3.mp3 | audio | 45549 | 19.012 | [18.8983, 19.012, 20.0228] | 494 | 1 | 0 |
| extra/audio/xt_en_noisy.wav | audio | 1940478 | 8.9472 | [7.8865, 8.9472, 28.4514] | 572 | 1 | 0 |
| audio/en_jfk.flac | audio | 1152693 | 6.4331 | [6.0942, 6.4331, 14.7864] | 608 | 1 | 0 |
| extra/pdf/xt_mixed_scan.pdf | pdf | 192820 | 6.1309 | [5.9415, 6.1309, 6.135] | 854 | 4 | 0 |
| video/big_buck_bunny.mp4 | video | 5510872 | 5.3554 | [5.3489, 5.3554, 5.3942] | 1651 | 1 | 0 |
| extra/audio/xt_silence.wav | audio | 64078 | 5.2043 | [5.0281, 5.2043, 5.4063] | 396 | 1 | 0 |
| extra/images/xt_ocr_dense_zh.png | image | 48554 | 4.5826 | [4.2148, 4.5826, 4.9798] | 518 | 1 | 0 |
| pdf/scanned_en.pdf | pdf | 1361696 | 4.1867 | [4.1424, 4.1867, 4.7173] | 916 | 1 | 0 |
| pdf/scanned_zh.pdf | pdf | 63480 | 3.8716 | [3.5694, 3.8716, 4.183] | 556 | 1 | 0 |
| extra/images/xt_ocr_simple.png | image | 13134 | 3.2002 | [3.1632, 3.2002, 3.4116] | 425 | 1 | 0 |
| extra/images/xt_ocr_rotated.png | image | 14593 | 3.1702 | [3.0328, 3.1702, 3.2003] | 419 | 1 | 0 |
| images/zh_easyocr_chinese.jpg | image | 59898 | 2.952 | [2.775, 2.952, 6.3779] | 412 | 1 | 0 |
| images/en_easyocr_english.png | image | 1740957 | 2.9156 | [2.9048, 2.9156, 3.0538] | 775 | 1 | 0 |
| images/en_tessdoc_eurotext.png | image | 31481 | 2.7665 | [2.6879, 2.7665, 3.0914] | 826 | 1 | 0 |
| pdf/en_paper_tracemonkey.pdf | pdf | 1016315 | 2.709 | [1.4158, 2.709, 3.2361] | 92932 | 14 | 0 |
| pdf/zh_wiki_python.pdf | pdf | 5636289 | 2.1854 | [2.1646, 2.1854, 2.2037] | 128660 | 64 | 9 |
| pdf/zh_wiki_microsoft.pdf | pdf | 3310344 | 1.5754 | [1.5207, 1.5754, 1.5784] | 52248 | 25 | 1 |
| extra/xlsx/xt_large.xlsx | xlsx | 335852 | 1.0813 | [1.0306, 1.0813, 1.1225] | 982017 | 1 | 1 |
| pdf/en_arxiv_attention.pdf | pdf | 2215244 | 0.7932 | [0.7834, 0.7932, 0.8014] | 46640 | 15 | 5 |
| html/zh_wikipedia.html | html | 984363 | 0.4072 | [0.3982, 0.4072, 0.5816] | 127378 | 18 | 25 |
| extra/video/xt_short.mp4 | video | 2046 | 0.2838 | [0.2801, 0.2838, 0.3293] | 693 | 1 | 0 |
| docx/calibre_demo.docx | docx | 1311881 | 0.1667 | [0.1401, 0.1667, 3.0178] | 10855 | 1 | 5 |
| extra/pdf/xt_large.pdf | pdf | 736205 | 0.1515 | [0.1402, 0.1515, 0.1823] | 91851 | 120 | 0 |
| xlsx/microsoft_sample.xlsx | xlsx | 83418 | 0.1513 | [0.1159, 0.1513, 4.6387] | 107252 | 1 | 1 |
| html/en_wikipedia.html | html | 332863 | 0.0813 | [0.0795, 0.0813, 0.1246] | 29906 | 14 | 7 |
| extra/dirs/mixed | collection | 4096 | 0.0792 | [0.0694, 0.0792, 0.3382] | 4522 | 17 | 8 |
| pptx/poi_SampleShow.pptx | pptx | 39083 | 0.0241 | [0.0217, 0.0241, 4.4496] | 774 | 2 | 0 |
| extra/edge/docx_named_pdf.pdf | docx | 39862 | 0.0225 | [0.0193, 0.0225, 0.0721] | 713 | 1 | 1 |
| pptx/pythonpptx_test.pptx | pptx | 37859 | 0.0195 | [0.0185, 0.0195, 0.0214] | 415 | 1 | 0 |
| extra/docx/xt_rich.docx | docx | 39862 | 0.0185 | [0.0185, 0.0185, 0.0406] | 700 | 1 | 1 |
| extra/pptx/xt_deck.pptx | pptx | 35869 | 0.0137 | [0.0137, 0.0137, 0.0189] | 611 | 4 | 1 |
| extra/xlsx/xt_formula_cached.xlsx | xlsx | 6798 | 0.0107 | [0.0092, 0.0107, 0.0317] | 488 | 1 | 1 |
| extra/xlsx/xt_workbook.xlsx | xlsx | 6252 | 0.01 | [0.0066, 0.01, 0.0117] | 773 | 3 | 3 |
| extra/pdf/xt_ruled_table.pdf | pdf | 134971 | 0.0092 | [0.008, 0.0092, 0.0649] | 558 | 1 | 1 |
| extra/xlsx/xt_formula_raw.xlsx | xlsx | 5027 | 0.0077 | [0.0076, 0.0077, 0.0081] | 515 | 1 | 1 |
| pdf/en_dummy.pdf | pdf | 13264 | 0.006 | [0.0037, 0.006, 0.598] | 366 | 1 | 0 |
| extra/edge/pdf_named_docx.docx | pdf | 160618 | 0.006 | [0.0052, 0.006, 0.0522] | 906 | 3 | 0 |
| extra/pdf/xt_bookmarked.pdf | pdf | 147397 | 0.0059 | [0.0054, 0.0059, 0.009] | 835 | 6 | 0 |
| extra/pdf/xt_truncated.pdf | pdf | 48185 | 0.0056 | [0.0054, 0.0056, 0.0144] | 439 | 0 | 0 |
| extra/pdf/xt_blank.pdf | pdf | 518 | 0.0055 | [0.0048, 0.0055, 0.0067] | 399 | 0 | 0 |
| extra/pdf/xt_cjk_mixed.pdf | pdf | 160618 | 0.0054 | [0.0052, 0.0054, 0.0076] | 902 | 3 | 0 |
| extra/pdf/xt_borderless_table.pdf | pdf | 133950 | 0.0047 | [0.0041, 0.0047, 0.0064] | 501 | 1 | 0 |
| extra/edge/unsupported.xyz | text | 50 | 0.0043 | [0.0034, 0.0043, 0.0192] | 354 | 1 | 0 |
| extra/epub/xt_book.epub | epub | 2280 | 0.0042 | [0.004, 0.0042, 0.0058] | 478 | 2 | 0 |
| extra/pdf/xt_rotated.pdf | pdf | 128439 | 0.0041 | [0.0037, 0.0041, 0.006] | 381 | 1 | 0 |
| extra/html/xt_noisy.html | html | 800 | 0.0038 | [0.0037, 0.0038, 0.004] | 573 | 2 | 1 |
| extra/edge/no_extension | text | 71 | 0.0033 | [0.0027, 0.0033, 0.0172] | 373 | 1 | 0 |
| extra/csv/xt_gbk.csv | csv | 101 | 0.0027 | [0.0023, 0.0027, 0.0063] | 506 | 1 | 1 |
| extra/text/xt_data.json | text | 62 | 0.0027 | [0.0026, 0.0027, 0.0027] | 423 | 1 | 0 |
| extra/csv/xt_comma.csv | csv | 119 | 0.0026 | [0.0023, 0.0026, 0.0096] | 508 | 1 | 1 |
| extra/csv/xt_semicolon.csv | csv | 119 | 0.0024 | [0.0023, 0.0024, 0.0035] | 497 | 1 | 1 |
| extra/csv/xt_tab.tsv | csv | 119 | 0.0024 | [0.0023, 0.0024, 0.0028] | 494 | 1 | 1 |
| extra/csv/xt_bom.csv | csv | 119 | 0.0024 | [0.0024, 0.0024, 0.0028] | 508 | 1 | 1 |
| extra/text/xt_code.py | text | 184 | 0.0024 | [0.0023, 0.0024, 0.0029] | 483 | 1 | 0 |
| extra/text/xt_log.txt | text | 125 | 0.0022 | [0.0021, 0.0022, 0.0023] | 442 | 1 | 0 |
| extra/md/xt_doc.md | markdown | 323 | 0.0021 | [0.0021, 0.0021, 0.0024] | 544 | 1 | 0 |
| extra/edge/empty.txt | text | 0 | 0.002 | [0.0017, 0.002, 0.0021] | 310 | 1 | 0 |

## 解析（准确度）
| sample | kind | token_recall | token_precision | shingle_recall | must_contain_ok | sections_ok | tables_ok |
| --- | --- | --- | --- | --- | --- | --- | --- |
| extra/html/xt_noisy.html | html | 0.8621 | 0.8621 | 0.6508 | True | True |  |
| html/en_wikipedia.html | html | 0.9749 | 0.8883 | 0.9035 | True |  |  |
| html/zh_wikipedia.html | html | 0.9924 | 0.803 | 0.9295 | True |  |  |
| docx/calibre_demo.docx | docx | 1.0 | 0.9617 | 0.9613 | True |  |  |
| pptx/poi_SampleShow.pptx | pptx | 1.0 | 0.6111 | 0.9688 | True |  |  |
| pptx/pythonpptx_test.pptx | pptx | 1.0 | 0.7143 | 1.0 | True |  |  |
| xlsx/microsoft_sample.xlsx | xlsx | 1.0 | 0.9999 | 0.9996 | True |  |  |
| pdf/en_dummy.pdf | pdf | 1.0 | 0.6 | 1.0 | True |  |  |
| pdf/en_paper_tracemonkey.pdf | pdf | 1.0 | 0.8956 | 0.9783 | True |  |  |
| pdf/en_arxiv_attention.pdf | pdf | 1.0 | 0.9427 | 0.9771 | True |  |  |
| pdf/zh_wiki_microsoft.pdf | pdf | 1.0 | 0.945 | 0.9816 | True |  |  |
| pdf/zh_wiki_python.pdf | pdf | 1.0 | 0.9816 | 0.9631 | True |  |  |
| extra/pdf/xt_ruled_table.pdf | pdf | 1.0 | 0.9444 | 0.9464 | True | True | True |
| extra/pdf/xt_borderless_table.pdf | pdf | 1.0 | 0.9444 | 1.0 | True | True | True |
| extra/pdf/xt_cjk_mixed.pdf | pdf | 1.0 | 0.9268 | 0.973 | True | True |  |
| extra/pdf/xt_bookmarked.pdf | pdf | 1.0 | 0.8519 | 0.88 | True | True |  |
| extra/pdf/xt_mixed_scan.pdf | pdf | 1.0 | 0.1389 | 0.7778 | True | True |  |
| extra/pdf/xt_rotated.pdf | pdf | 1.0 | 0.6 | 1.0 | True | True |  |
| extra/pdf/xt_large.pdf | pdf | 1.0 | 0.985 | 0.9983 | True | True |  |
| extra/docx/xt_rich.docx | docx | 1.0 | 0.6429 | 0.6714 | True | True | True |
| extra/pptx/xt_deck.pptx | pptx | 1.0 | 0.6176 | 0.6571 | True | True | True |
| extra/xlsx/xt_workbook.xlsx | xlsx | 1.0 | 0.9412 | 0.7785 | False | True |  |
| extra/xlsx/xt_formula_raw.xlsx | xlsx | 1.0 | 0.5 | 0.4286 | True | True |  |
| extra/xlsx/xt_large.xlsx | xlsx | 1.0 | 1.0 | 1.0 | True | True |  |
| extra/csv/xt_comma.csv | csv | 1.0 | 0.9231 | 0.2603 | False | True |  |
| extra/csv/xt_semicolon.csv | csv | 1.0 | 0.9231 | 0.3014 | True | True |  |
| extra/csv/xt_bom.csv | csv | 1.0 | 0.9231 | 0.2603 | True | True |  |
| extra/csv/xt_gbk.csv | csv | 1.0 | 0.6923 | 0.3115 | True | True |  |
| extra/md/xt_doc.md | markdown | 1.0 | 0.931 | 1.0 | True | True |  |
| extra/text/xt_code.py | text | 1.0 | 0.92 | 1.0 | True | True |  |
| extra/text/xt_data.json | text | 1.0 | 0.8182 | 1.0 | True | True |  |
| extra/text/xt_log.txt | text | 1.0 | 0.9259 | 1.0 | True | True |  |
| extra/edge/docx_named_pdf.pdf | docx | 1.0 | 0.6316 | 0.7643 | True | True |  |
| extra/xlsx/xt_formula_cached.xlsx | xlsx | 1.0 | 0.9565 | 0.8333 | True | True |  |

## PDF 各开关
| sample | variant | median_s | chars | tables | same_as_default |
| --- | --- | --- | --- | --- | --- |
| pdf/en_dummy.pdf | default | 0.0032 | 366 | 0 |  |
| pdf/en_dummy.pdf | tables_off | 0.0035 | 365 | 0 | False |
| pdf/en_dummy.pdf | no_images | 0.0031 | 366 | 0 | True |
| pdf/en_dummy.pdf | tables_on | 0.0038 | 364 | 0 | False |
| pdf/en_paper_tracemonkey.pdf | default | 1.5877 | 92932 | 0 |  |
| pdf/en_paper_tracemonkey.pdf | tables_off | 0.2337 | 92931 | 0 | False |
| pdf/en_paper_tracemonkey.pdf | no_images | 1.4872 | 84061 | 0 | False |
| pdf/en_paper_tracemonkey.pdf | tables_on | 2.5988 | 92930 | 0 | False |
| pdf/en_arxiv_attention.pdf | default | 0.8505 | 46640 | 5 |  |
| pdf/en_arxiv_attention.pdf | tables_off | 0.3395 | 41368 | 0 | False |
| pdf/en_arxiv_attention.pdf | no_images | 0.7427 | 46341 | 5 | False |
| pdf/en_arxiv_attention.pdf | tables_on | 1.4963 | 46638 | 5 | False |
| pdf/zh_wiki_microsoft.pdf | default | 1.7121 | 52248 | 1 |  |
| pdf/zh_wiki_microsoft.pdf | tables_off | 1.4297 | 52087 | 0 | False |
| pdf/zh_wiki_microsoft.pdf | no_images | 1.6922 | 50371 | 1 | False |
| pdf/zh_wiki_microsoft.pdf | tables_on | 3.121 | 52246 | 1 | False |
| pdf/zh_wiki_python.pdf | default | 2.3648 | 128660 | 9 |  |
| pdf/zh_wiki_python.pdf | tables_off | 1.8331 | 127570 | 0 | False |
| pdf/zh_wiki_python.pdf | no_images | 2.3433 | 127828 | 9 | False |
| pdf/zh_wiki_python.pdf | tables_on | 6.8037 | 128658 | 9 | False |
| extra/pdf/xt_ruled_table.pdf | default | 0.0089 | 558 | 1 |  |
| extra/pdf/xt_ruled_table.pdf | tables_off | 0.0046 | 495 | 0 | False |
| extra/pdf/xt_ruled_table.pdf | no_images | 0.0085 | 558 | 1 | True |
| extra/pdf/xt_ruled_table.pdf | tables_on | 0.009 | 556 | 1 | False |
| extra/pdf/xt_borderless_table.pdf | default | 0.0045 | 501 | 0 |  |
| extra/pdf/xt_borderless_table.pdf | tables_off | 0.0046 | 500 | 0 | False |
| extra/pdf/xt_borderless_table.pdf | no_images | 0.0046 | 501 | 0 | True |
| extra/pdf/xt_borderless_table.pdf | tables_on | 0.0071 | 499 | 0 | False |
| extra/pdf/xt_cjk_mixed.pdf | default | 0.0053 | 902 | 0 |  |
| extra/pdf/xt_cjk_mixed.pdf | tables_off | 0.0047 | 901 | 0 | False |
| extra/pdf/xt_cjk_mixed.pdf | no_images | 0.0048 | 902 | 0 | True |
| extra/pdf/xt_cjk_mixed.pdf | tables_on | 0.0137 | 900 | 0 | False |
| extra/pdf/xt_bookmarked.pdf | default | 0.0056 | 835 | 0 |  |
| extra/pdf/xt_bookmarked.pdf | tables_off | 0.0046 | 834 | 0 | False |
| extra/pdf/xt_bookmarked.pdf | no_images | 0.0048 | 835 | 0 | True |
| extra/pdf/xt_bookmarked.pdf | tables_on | 0.0123 | 833 | 0 | False |
| pdf/scanned_zh.pdf | default | 3.8324 | 556 | 0 |  |
| pdf/scanned_zh.pdf | tables_off | 3.7055 | 555 | 0 | False |
| pdf/scanned_zh.pdf | no_images | 4.4531 | 450 | 0 | False |
| pdf/scanned_zh.pdf | tables_on | 4.0246 | 554 | 0 | False |
| pdf/scanned_en.pdf | default | 4.4722 | 916 | 0 |  |
| pdf/scanned_en.pdf | tables_off | 4.4433 | 915 | 0 | False |
| pdf/scanned_en.pdf | no_images | 4.3543 | 811 | 0 | False |
| pdf/scanned_en.pdf | tables_on | 4.4633 | 914 | 0 | False |
| extra/pdf/xt_mixed_scan.pdf | default | 5.8556 | 854 | 0 |  |
| extra/pdf/xt_mixed_scan.pdf | tables_off | 5.9411 | 853 | 0 | False |
| extra/pdf/xt_mixed_scan.pdf | no_images | 6.1179 | 656 | 0 | False |
| extra/pdf/xt_mixed_scan.pdf | tables_on | 6.5559 | 852 | 0 | False |
| extra/pdf/xt_rotated.pdf | default | 0.0058 | 381 | 0 |  |
| extra/pdf/xt_rotated.pdf | tables_off | 0.005 | 380 | 0 | False |
| extra/pdf/xt_rotated.pdf | no_images | 0.0046 | 381 | 0 | True |
| extra/pdf/xt_rotated.pdf | tables_on | 0.0076 | 379 | 0 | False |
| extra/pdf/xt_blank.pdf | default | 0.0074 | 399 | 0 |  |
| extra/pdf/xt_blank.pdf | tables_off | 0.0068 | 398 | 0 | False |
| extra/pdf/xt_blank.pdf | no_images | 0.006 | 399 | 0 | True |
| extra/pdf/xt_blank.pdf | tables_on | 0.0068 | 397 | 0 | False |
| extra/pdf/xt_large.pdf | default | 0.1684 | 91851 | 0 |  |
| extra/pdf/xt_large.pdf | tables_off | 0.1231 | 91850 | 0 | False |
| extra/pdf/xt_large.pdf | no_images | 0.1637 | 91851 | 0 | True |
| extra/pdf/xt_large.pdf | tables_on | 1.8102 | 91849 | 0 | False |
| extra/pdf/xt_truncated.pdf | default | 0.006 | 439 | 0 |  |
| extra/pdf/xt_truncated.pdf | tables_off | 0.0061 | 438 | 0 | False |
| extra/pdf/xt_truncated.pdf | no_images | 0.0062 | 439 | 0 | True |
| extra/pdf/xt_truncated.pdf | tables_on | 0.0088 | 437 | 0 | False |
| extra/edge/pdf_named_docx.docx | default | 0.0064 | 906 | 0 |  |
| extra/edge/pdf_named_docx.docx | tables_off | 0.0057 | 905 | 0 | False |
| extra/edge/pdf_named_docx.docx | no_images | 0.0057 | 906 | 0 | True |
| extra/edge/pdf_named_docx.docx | tables_on | 0.0155 | 904 | 0 | False |

## CLI 端到端
| sample | kind | cli_s | chars |
| --- | --- | --- | --- |
| docx/calibre_demo.docx | docx | 0.6343 | 10854 |
| pptx/poi_SampleShow.pptx | pptx | 0.3254 | 773 |
| pptx/pythonpptx_test.pptx | pptx | 0.318 | 414 |
| xlsx/microsoft_sample.xlsx | xlsx | 0.3994 | 107251 |
| pdf/en_dummy.pdf | pdf | 0.3093 | 365 |
| pdf/en_paper_tracemonkey.pdf | pdf | 0.3774 | 92931 |
| pdf/en_arxiv_attention.pdf | pdf | 0.3414 | 48262 |
| pdf/zh_wiki_microsoft.pdf | pdf | 0.3408 | 52279 |
| pdf/zh_wiki_python.pdf | pdf | 0.3672 | 130054 |
| images/zh_easyocr_chinese.jpg | image | 0.4238 | 411 |
| images/en_easyocr_english.png | image | 0.3264 | 774 |
| images/en_tessdoc_eurotext.png | image | 0.3875 | 825 |
| audio/zh_funasr_example.wav | audio | 0.3185 | 439 |
| audio/en_jfk.flac | audio | 0.3181 | 607 |
| video/big_buck_bunny.mp4 | video | 0.3417 | 1650 |
| html/zh_wikipedia.html | html | 0.4527 | 127377 |
| html/en_wikipedia.html | html | 0.4124 | 29905 |
| extra/pdf/xt_ruled_table.pdf | pdf | 0.3486 | 634 |
| extra/pdf/xt_borderless_table.pdf | pdf | 0.3345 | 500 |
| extra/pdf/xt_cjk_mixed.pdf | pdf | 0.3494 | 901 |
| extra/pdf/xt_bookmarked.pdf | pdf | 0.5107 | 834 |
| pdf/scanned_zh.pdf | pdf | 0.3579 | 555 |
| pdf/scanned_en.pdf | pdf | 0.3824 | 915 |
| extra/pdf/xt_mixed_scan.pdf | pdf | 0.3337 | 778 |
| extra/pdf/xt_rotated.pdf | pdf | 0.335 | 380 |
| extra/pdf/xt_blank.pdf | pdf | 0.3421 | 396 |
| extra/pdf/xt_large.pdf | pdf | 0.3373 | 91850 |
| extra/pdf/xt_truncated.pdf | pdf | 0.3604 | 436 |
| extra/docx/xt_rich.docx | docx | 0.3586 | 699 |
| extra/pptx/xt_deck.pptx | pptx | 0.3369 | 610 |
| extra/xlsx/xt_workbook.xlsx | xlsx | 0.3924 | 772 |
| extra/xlsx/xt_formula_raw.xlsx | xlsx | 0.418 | 514 |
| extra/xlsx/xt_large.xlsx | xlsx | 0.3618 | 982016 |
| extra/csv/xt_comma.csv | csv | 0.3162 | 507 |
| extra/csv/xt_semicolon.csv | csv | 0.2888 | 496 |
| extra/csv/xt_tab.tsv | csv | 0.3224 | 493 |
| extra/csv/xt_bom.csv | csv | 0.3336 | 507 |
| extra/csv/xt_gbk.csv | csv | 0.3316 | 505 |
| extra/html/xt_noisy.html | html | 0.3063 | 572 |
| extra/md/xt_doc.md | markdown | 0.31 | 543 |
| extra/text/xt_code.py | text | 0.3202 | 482 |
| extra/text/xt_data.json | text | 0.3405 | 422 |
| extra/text/xt_log.txt | text | 0.3072 | 441 |
| extra/epub/xt_book.epub | epub | 0.4591 | 477 |
| extra/images/xt_ocr_simple.png | image | 0.3224 | 424 |
| extra/images/xt_ocr_dense_zh.png | image | 0.3144 | 517 |
| extra/images/xt_ocr_rotated.png | image | 0.3332 | 418 |
| extra/audio/xt_zh_mp3.mp3 | audio | 0.3621 | 493 |
| extra/audio/xt_en_noisy.wav | audio | 0.3039 | 571 |
| extra/audio/xt_silence.wav | audio | 0.299 | 395 |
| extra/audio/xt_long_zh.wav | audio | 0.323 | 545 |
| extra/video/xt_speech.mp4 | video | 0.3052 | 1081 |
| extra/video/xt_short.mp4 | video | 0.2974 | 692 |
| extra/edge/docx_named_pdf.pdf | docx | 0.3152 | 705 |
| extra/edge/pdf_named_docx.docx | pdf | 0.3573 | 905 |
| extra/edge/no_extension | text | 0.397 | 372 |
| extra/edge/empty.txt | text | 0.3444 | 309 |
| extra/edge/unsupported.xyz | text | 0.2956 | 353 |
| extra/dirs/mixed | collection | 0.3364 | 4590 |
| extra/xlsx/xt_formula_cached.xlsx | xlsx | 0.3036 | 487 |

## 输出格式
| sample | kind | md_s | text_s | json_s | md_words_missing_in_json | json_words_missing_in_md |
| --- | --- | --- | --- | --- | --- | --- |
| docx/calibre_demo.docx | docx | 0.0686 | 0.0659 | 0.0679 | 12 | 0 |
| xlsx/microsoft_sample.xlsx | xlsx | 0.0784 | 0.0724 | 0.1118 | 2 | 0 |
| pdf/en_dummy.pdf | pdf | 0.0049 | 0.0034 | 0.0035 | 2 | 0 |
| pdf/en_paper_tracemonkey.pdf | pdf | 1.6369 | 1.6034 | 1.6311 | 87 | 0 |
| pdf/en_arxiv_attention.pdf | pdf | 0.9304 | 0.9212 | 0.9002 | 11 | 0 |
| pdf/zh_wiki_microsoft.pdf | pdf | 1.8202 | 1.8414 | 1.8212 | 24 | 0 |
| pdf/zh_wiki_python.pdf | pdf | 2.5248 | 2.5004 | 2.4802 | 14 | 0 |
| html/zh_wikipedia.html | html | 0.4133 | 0.4032 | 0.3984 | 1 | 0 |
| html/en_wikipedia.html | html | 0.089 | 0.0789 | 0.1463 | 1 | 0 |
| extra/pdf/xt_ruled_table.pdf | pdf | 0.0121 | 0.0089 | 0.0091 | 1 | 0 |
| extra/pdf/xt_borderless_table.pdf | pdf | 0.005 | 0.0044 | 0.0044 | 1 | 0 |
| extra/pdf/xt_cjk_mixed.pdf | pdf | 0.0052 | 0.0051 | 0.0051 | 2 | 0 |
| extra/pdf/xt_bookmarked.pdf | pdf | 0.0063 | 0.0056 | 0.0054 | 1 | 0 |
| pdf/scanned_zh.pdf | pdf | 3.6908 | 3.8967 | 3.7511 | 14 | 0 |
| pdf/scanned_en.pdf | pdf | 4.4223 | 4.2018 | 4.2502 | 14 | 0 |
| extra/pdf/xt_mixed_scan.pdf | pdf | 6.091 | 6.1087 | 5.6337 | 16 | 0 |
| extra/pdf/xt_rotated.pdf | pdf | 0.0046 | 0.0041 | 0.0039 | 2 | 0 |
| extra/pdf/xt_blank.pdf | pdf | 0.0054 | 0.0054 | 0.0056 | 0 | 0 |
| extra/pdf/xt_large.pdf | pdf | 0.1577 | 0.1566 | 0.1592 | 0 | 0 |
| extra/pdf/xt_truncated.pdf | pdf | 0.0073 | 0.0064 | 0.0062 | 0 | 0 |
| extra/docx/xt_rich.docx | docx | 0.0174 | 0.0174 | 0.0174 | 13 | 0 |
| extra/xlsx/xt_workbook.xlsx | xlsx | 0.0117 | 0.006 | 0.0066 | 4 | 0 |
| extra/xlsx/xt_formula_raw.xlsx | xlsx | 0.0075 | 0.0081 | 0.0078 | 2 | 0 |
| extra/xlsx/xt_large.xlsx | xlsx | 1.0873 | 1.168 | 1.1628 | 2 | 0 |
| extra/html/xt_noisy.html | html | 0.0055 | 0.0034 | 0.0039 | 2 | 0 |
| extra/edge/docx_named_pdf.pdf | docx | 0.0171 | 0.0161 | 0.0158 | 14 | 0 |
| extra/edge/pdf_named_docx.docx | pdf | 0.0056 | 0.0054 | 0.0053 | 2 | 0 |
| extra/xlsx/xt_formula_cached.xlsx | xlsx | 0.0143 | 0.0096 | 0.0107 | 2 | 0 |

## 预算与续读
| sample | budget | chunks | coverage | seconds | cursor_stuck |
| --- | --- | --- | --- | --- | --- |
| xlsx/microsoft_sample.xlsx | 3000 | 8 | 1.015 | 0.631 | False |
| xlsx/microsoft_sample.xlsx | 8000 | 3 | 1.004 | 0.272 | False |
| pdf/en_dummy.pdf | 3000 | 1 | 1.0 | 0.003 | False |
| pdf/en_dummy.pdf | 8000 | 1 | 1.0 | 0.004 | False |
| pdf/en_paper_tracemonkey.pdf | 3000 | 8 | 1.001 | 12.674 | False |
| pdf/en_paper_tracemonkey.pdf | 8000 | 3 | 1.0 | 4.689 | False |
| pdf/en_arxiv_attention.pdf | 3000 | 4 | 1.001 | 3.443 | False |
| pdf/en_arxiv_attention.pdf | 8000 | 2 | 1.0 | 1.726 | False |
| pdf/zh_wiki_microsoft.pdf | 3000 | 8 | 1.001 | 13.758 | False |
| pdf/zh_wiki_microsoft.pdf | 8000 | 3 | 1.0 | 5.163 | False |
| pdf/zh_wiki_python.pdf | 3000 | 18 | 1.001 | 42.75 | False |
| pdf/zh_wiki_python.pdf | 8000 | 7 | 1.0 | 16.533 | False |
| extra/pdf/xt_ruled_table.pdf | 3000 | 1 | 1.0 | 0.009 | False |
| extra/pdf/xt_ruled_table.pdf | 8000 | 1 | 1.0 | 0.009 | False |
| extra/pdf/xt_borderless_table.pdf | 3000 | 1 | 1.0 | 0.004 | False |
| extra/pdf/xt_borderless_table.pdf | 8000 | 1 | 1.0 | 0.004 | False |
| extra/pdf/xt_cjk_mixed.pdf | 3000 | 1 | 1.0 | 0.005 | False |
| extra/pdf/xt_cjk_mixed.pdf | 8000 | 1 | 1.0 | 0.005 | False |
| extra/pdf/xt_bookmarked.pdf | 3000 | 1 | 1.0 | 0.006 | False |
| extra/pdf/xt_bookmarked.pdf | 8000 | 1 | 1.0 | 0.005 | False |
| pdf/scanned_zh.pdf | 3000 | 1 | 1.0 | 3.729 | False |
| pdf/scanned_zh.pdf | 8000 | 1 | 1.0 | 3.628 | False |
| pdf/scanned_en.pdf | 3000 | 1 | 1.0 | 4.805 | False |
| pdf/scanned_en.pdf | 8000 | 1 | 1.0 | 4.126 | False |
| extra/pdf/xt_mixed_scan.pdf | 3000 | 1 | 1.0 | 6.295 | False |
| extra/pdf/xt_mixed_scan.pdf | 8000 | 1 | 1.0 | 6.293 | False |
| extra/pdf/xt_rotated.pdf | 3000 | 1 | 1.0 | 0.004 | False |
| extra/pdf/xt_rotated.pdf | 8000 | 1 | 1.0 | 0.004 | False |
| extra/pdf/xt_blank.pdf | 3000 | 1 | 1.0 | 0.005 | False |
| extra/pdf/xt_blank.pdf | 8000 | 1 | 1.0 | 0.006 | False |
| extra/pdf/xt_large.pdf | 3000 | 24 | 1.003 | 3.727 | False |
| extra/pdf/xt_large.pdf | 8000 | 9 | 1.001 | 1.329 | False |
| extra/pdf/xt_truncated.pdf | 3000 | 1 | 1.0 | 0.006 | False |
| extra/pdf/xt_truncated.pdf | 8000 | 1 | 1.0 | 0.006 | False |
| extra/xlsx/xt_workbook.xlsx | 3000 | 1 | 1.0 | 0.006 | False |
| extra/xlsx/xt_workbook.xlsx | 8000 | 1 | 1.0 | 0.007 | False |
| extra/xlsx/xt_formula_raw.xlsx | 3000 | 1 | 1.0 | 0.008 | False |
| extra/xlsx/xt_formula_raw.xlsx | 8000 | 1 | 1.0 | 0.007 | False |
| extra/xlsx/xt_large.xlsx | 3000 | 76 | 1.058 | 83.015 | False |
| extra/xlsx/xt_large.xlsx | 8000 | 28 | 1.021 | 30.12 | False |
| extra/edge/pdf_named_docx.docx | 3000 | 1 | 1.0 | 0.006 | False |
| extra/edge/pdf_named_docx.docx | 8000 | 1 | 1.0 | 0.005 | False |
| extra/xlsx/xt_formula_cached.xlsx | 3000 | 1 | 1.0 | 0.009 | False |
| extra/xlsx/xt_formula_cached.xlsx | 8000 | 1 | 1.0 | 0.009 | False |

## 结构视图
| sample | full_chars | outline_chars | ratio | toc_entries | headings_expected | headings_actual |
| --- | --- | --- | --- | --- | --- | --- |
| docx/calibre_demo.docx | 9079 | 231 | 0.0254 | 16 | None | 16 |
| xlsx/microsoft_sample.xlsx | 82899 | 121 | 0.0015 | 1 | None | 0 |
| pdf/en_dummy.pdf | 14 | 14 | 1.0 | 1 | None | 0 |
| pdf/en_paper_tracemonkey.pdf | 83698 | 719 | 0.0086 | 20 | None | 16 |
| pdf/en_arxiv_attention.pdf | 41282 | 1100 | 0.0266 | 22 | None | 14 |
| pdf/zh_wiki_microsoft.pdf | 48257 | 1279 | 0.0265 | 41 | None | 36 |
| pdf/zh_wiki_python.pdf | 124274 | 3236 | 0.026 | 41 | None | 74 |
| extra/pdf/xt_ruled_table.pdf | 123 | 18 | 0.1463 | 1 | None | 1 |
| extra/pdf/xt_borderless_table.pdf | 123 | 18 | 0.1463 | 1 | None | 1 |
| extra/pdf/xt_cjk_mixed.pdf | 463 | 20 | 0.0432 | 3 | 3 | 3 |
| extra/pdf/xt_bookmarked.pdf | 269 | 53 | 0.197 | 6 | 6 | 6 |
| pdf/scanned_zh.pdf | 40 | 3 | 0.075 | 1 | None | 0 |
| pdf/scanned_en.pdf | 359 | 42 | 0.117 | 1 | None | 0 |
| extra/pdf/xt_mixed_scan.pdf | 127 | 19 | 0.1496 | 4 | None | 2 |
| extra/pdf/xt_rotated.pdf | 17 | 17 | 1.0 | 1 | None | 0 |
| extra/pdf/xt_blank.pdf | 0 | 0 | 0.0 | 1 | None | 0 |
| extra/pdf/xt_large.pdf | 87707 | 2171 | 0.0248 | 41 | None | 120 |
| extra/pdf/xt_truncated.pdf | 0 | 0 | 0.0 | 3 | None | 0 |
| extra/docx/xt_rich.docx | 191 | 16 | 0.0838 | 3 | None | 3 |
| extra/xlsx/xt_workbook.xlsx | 169 | 40 | 0.2367 | 3 | None | 0 |
| extra/xlsx/xt_formula_raw.xlsx | 82 | 17 | 0.2073 | 1 | None | 0 |
| extra/xlsx/xt_large.xlsx | 778999 | 121 | 0.0002 | 1 | None | 0 |
| extra/edge/docx_named_pdf.pdf | 191 | 16 | 0.0838 | 3 | None | 3 |
| extra/edge/pdf_named_docx.docx | 463 | 20 | 0.0432 | 3 | None | 3 |
| extra/xlsx/xt_formula_cached.xlsx | 52 | 17 | 0.3269 | 1 | None | 0 |

## 检索
| sample | pattern | expected_hits | total_hits | seconds | hit_ratio |
| --- | --- | --- | --- | --- | --- |
| pdf/en_arxiv_attention.pdf | Transformer |  | 27 | 0.9132 |  |
| pdf/zh_wiki_microsoft.pdf | \d{4}-\d{2}-\d{2} |  | 186 | 1.7553 |  |
| pdf/zh_wiki_python.pdf | Transformer |  | 2 | 2.5022 |  |
| pdf/zh_wiki_python.pdf | \d{4}-\d{2}-\d{2} |  | 512 | 2.5183 |  |
| html/zh_wikipedia.html | Transformer |  | 2 | 0.388 |  |
| html/zh_wikipedia.html | \d{4}-\d{2}-\d{2} |  | 268 | 0.4158 |  |
| html/en_wikipedia.html | \d{4}-\d{2}-\d{2} |  | 4 | 0.0756 |  |
| extra/pdf/xt_ruled_table.pdf | \d{4}-\d{2}-\d{2} |  | 3 | 0.0108 |  |
| extra/pdf/xt_borderless_table.pdf | \d{4}-\d{2}-\d{2} |  | 3 | 0.0041 |  |
| extra/pdf/xt_cjk_mixed.pdf | 第一章 |  | 1 | 0.0053 |  |
| extra/pdf/xt_cjk_mixed.pdf | \d{4}-\d{2}-\d{2} |  | 1 | 0.0052 |  |
| extra/pdf/xt_bookmarked.pdf | \d{4}-\d{2}-\d{2} |  | 1 | 0.005 |  |
| extra/docx/xt_rich.docx | \d{4}-\d{2}-\d{2} |  | 3 | 0.016 |  |
| extra/edge/docx_named_pdf.pdf | \d{4}-\d{2}-\d{2} |  | 3 | 0.0203 |  |

## 缓存
| sample | cold_s | warm2_s | speedup | cache_warm | cache_changed |
| --- | --- | --- | --- | --- | --- |
| docx/calibre_demo.docx | 0.0643 | 0.0036 | 17.9 | hit | hit |
| xlsx/microsoft_sample.xlsx | 0.143 | 0.0033 | 43.4 | hit | hit |
| pdf/en_dummy.pdf | 0.0032 | 0.0017 | 2.0 | hit | hit |
| pdf/en_paper_tracemonkey.pdf | 1.5012 | 0.0044 | 343.5 | hit | hit |
| pdf/en_arxiv_attention.pdf | 0.8582 | 0.0054 | 159.0 | hit | hit |
| pdf/zh_wiki_microsoft.pdf | 1.7228 | 0.0069 | 250.5 | hit | hit |
| pdf/zh_wiki_python.pdf | 2.3725 | 0.0114 | 208.8 | hit | hit |
| extra/pdf/xt_ruled_table.pdf | 0.0116 | 0.0019 | 6.2 | hit | hit |
| extra/pdf/xt_borderless_table.pdf | 0.0043 | 0.0019 | 2.3 | hit | hit |
| extra/pdf/xt_cjk_mixed.pdf | 0.0057 | 0.0022 | 2.6 | hit | hit |
| extra/pdf/xt_bookmarked.pdf | 0.0063 | 0.002 | 3.2 | hit | hit |
| pdf/scanned_zh.pdf | 4.5261 | 0.0028 | 1616.7 | hit | hit |
| pdf/scanned_en.pdf | 4.8158 | 0.0028 | 1726.3 | hit | hit |
| extra/pdf/xt_mixed_scan.pdf | 6.1961 | 0.002 | 3125.4 | hit | hit |
| extra/pdf/xt_rotated.pdf | 0.0044 | 0.0019 | 2.3 | hit | hit |
| extra/pdf/xt_blank.pdf | 0.0052 | 0.0016 | 3.2 | hit | hit |
| extra/pdf/xt_large.pdf | 0.1556 | 0.0092 | 17.0 | hit | hit |
| extra/pdf/xt_truncated.pdf | 0.0072 | 0.0019 | 3.8 | hit | hit |
| extra/docx/xt_rich.docx | 0.017 | 0.0021 | 8.2 | hit | hit |
| extra/xlsx/xt_workbook.xlsx | 0.0081 | 0.0019 | 4.2 | hit | hit |
| extra/xlsx/xt_formula_raw.xlsx | 0.008 | 0.002 | 4.0 | hit | hit |
| extra/xlsx/xt_large.xlsx | 1.0352 | 0.011 | 93.9 | hit | hit |
| extra/edge/docx_named_pdf.pdf | 0.0171 | 0.0021 | 8.0 | hit | hit |
| extra/edge/pdf_named_docx.docx | 0.0056 | 0.0021 | 2.6 | hit | hit |
| extra/xlsx/xt_formula_cached.xlsx | 0.0107 | 0.0019 | 5.7 | hit | hit |

## 目录模式
| serial_s | parallel_s | speedup | same_text | file_count | skipped |
| --- | --- | --- | --- | --- | --- |
| 0.07 | 0.137 | 0.51 | True | 9 | 3 |

## OCR / ASR
| sample | kind | seconds | char_f1 | cer | hyp_preview |
| --- | --- | --- | --- | --- | --- |
| pdf/scanned_zh.pdf | pdf | 4.265 | 1.0 |  | 愚园路
西
东
315
309
W
Yuyuan Rd.
E |
| pdf/scanned_en.pdf | pdf | 4.047 | 1.0 |  | Reduce your risk of coronavirus infection:
Clean hands with soap and water
or alcohol-based hand rub
Cover nose and mout |
| extra/images/xt_ocr_simple.png | image | 3.255 | 1.0 |  | 订单编号 A-2024-0018
金额1,234.00 |
| extra/images/xt_ocr_dense_zh.png | image | 4.268 | 1.0 |  | 这是一段用于测试中文光学字符识别的密集文字，包含数字2024 与标点符号，用来检验识别准确率。
第二行同样包含一些关键数字 56,780.50 和日期 2024-01-15。 |
| extra/images/xt_ocr_rotated.png | image | 3.174 | 1.0 |  | 旋转的 OCR 样图 ROTATED |
| extra/audio/xt_zh_mp3.mp3 | audio | 20.975 |  | 0.05 | 欢迎大家来体验达摩院推出的语音识别模型 |
| extra/audio/xt_en_noisy.wav | audio | 12.787 |  | 0.0435 | And so, my fellow Americans, ask not what your country can do for you. Ask what you can do for your country. |
| extra/audio/xt_silence.wav | audio | 4.168 |  |  |  |
| extra/audio/xt_long_zh.wav | audio | 29.422 |  | 0.05 | 欢迎大家来体验达摩院推出的语音识别模型欢迎大家来体验达摩院推出的语音识别模型欢迎大家来体验达摩院推出的语音识别模型欢迎大家来体验达摩院推出的语音识别模型欢迎大家来体验达摩院推出的语音识别模型 |
| extra/video/xt_speech.mp4 | video | 21.53 |  | 0.05 | 欢迎大家来体验达摩院推出的语音识别模型 |

## 边界与错误
| sample | ok | seconds | message |
| --- | --- | --- | --- |
| extra/pdf/xt_encrypted.pdf | True | 0.045 | DocechoError: 无法打开 PDF: 文档已加密，需要口令才能读取（请先解密再读） |
| extra/edge/corrupt.bin | True | 0.027 | DocechoError: 暂不支持的文件类型: unknown（.bin） |

## MCP
| tools | count | ok | startup_s |
| --- | --- | --- | --- |
| ['read'] | 1 | True | 2.595 |

