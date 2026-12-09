# docecho 基准测试报告

- 标签：`baseline`
- 样本数：62（公开 17 + 合成 45）
- 冷解析重复次数：1
- 机器：16 cores / 3.12.13 / nt

## 冷解析（速度）
| sample | kind | bytes | median_s | spread_s | chars | sections | tables |
| --- | --- | --- | --- | --- | --- | --- | --- |
| extra/audio/xt_long_zh.wav | audio | 887548 | 39.2894 | [38.8573, 39.2894, 51.2117] | 546 | 1 | 0 |
| extra/video/xt_speech.mp4 | video | 52660 | 25.4737 | [23.7146, 25.4737, 33.3454] | 1082 | 1 | 0 |
| extra/audio/xt_zh_mp3.mp3 | audio | 45549 | 23.6081 | [21.1493, 23.6081, 31.5402] | 494 | 1 | 0 |
| audio/zh_funasr_example.wav | audio | 177572 | 18.0572 | [18.0478, 18.0572, 18.1467] | 440 | 1 | 0 |
| extra/audio/xt_en_noisy.wav | audio | 1940478 | 6.8521 | [6.5845, 6.8521, 12.5864] | 572 | 1 | 0 |
| extra/images/xt_ocr_dense_zh.png | image | 48554 | 6.5469 | [6.1004, 6.5469, 8.4316] | 518 | 1 | 0 |
| audio/en_jfk.flac | audio | 1152693 | 6.4015 | [6.354, 6.4015, 8.5622] | 608 | 1 | 0 |
| extra/pdf/xt_truncated.pdf | pdf | 48185 | 6.3783 | [6.1402, 6.3783, 6.5882] | 437 | 0 | 0 |
| extra/pdf/xt_mixed_scan.pdf | pdf | 192820 | 6.3577 | [6.2011, 6.3577, 6.4983] | 779 | 4 | 0 |
| video/big_buck_bunny.mp4 | video | 5510872 | 5.7048 | [5.6677, 5.7048, 5.7561] | 1651 | 1 | 0 |
| extra/audio/xt_silence.wav | audio | 64078 | 5.1549 | [4.8746, 5.1549, 5.2548] | 396 | 1 | 0 |
| pdf/scanned_en.pdf | pdf | 1361696 | 4.5557 | [4.3698, 4.5557, 4.6411] | 916 | 1 | 0 |
| extra/images/xt_ocr_rotated.png | image | 14593 | 4.5112 | [4.1215, 4.5112, 4.5944] | 419 | 1 | 0 |
| pdf/scanned_zh.pdf | pdf | 63480 | 4.142 | [3.9379, 4.142, 4.3062] | 556 | 1 | 0 |
| extra/images/xt_ocr_simple.png | image | 13134 | 3.5604 | [3.3014, 3.5604, 3.7595] | 425 | 1 | 0 |
| images/en_easyocr_english.png | image | 1740957 | 3.176 | [2.7255, 3.176, 3.4606] | 775 | 1 | 0 |
| images/zh_easyocr_chinese.jpg | image | 59898 | 3.0214 | [2.5682, 3.0214, 3.0913] | 412 | 1 | 0 |
| extra/pdf/xt_blank.pdf | pdf | 518 | 2.9659 | [2.8915, 2.9659, 3.2018] | 397 | 0 | 0 |
| images/en_tessdoc_eurotext.png | image | 31481 | 2.8444 | [2.7989, 2.8444, 2.9615] | 826 | 1 | 0 |
| pdf/zh_wiki_python.pdf | pdf | 5636289 | 2.1585 | [2.1551, 2.1585, 2.1745] | 130055 | 64 | 9 |
| extra/xlsx/xt_large.xlsx | xlsx | 335852 | 2.1375 | [2.1195, 2.1375, 2.141] | 982017 | 1 | 1 |
| pdf/zh_wiki_microsoft.pdf | pdf | 3310344 | 1.5568 | [1.5534, 1.5568, 1.5811] | 52280 | 25 | 1 |
| pdf/en_paper_tracemonkey.pdf | pdf | 1016315 | 1.4541 | [1.4477, 1.4541, 1.4853] | 92932 | 14 | 0 |
| extra/dirs/mixed | collection | 4096 | 1.4129 | [1.3836, 1.4129, 1.9316] | 4599 | 17 | 8 |
| pdf/en_arxiv_attention.pdf | pdf | 2215244 | 0.7731 | [0.7632, 0.7731, 0.776] | 48263 | 15 | 5 |
| html/zh_wikipedia.html | html | 984363 | 0.3984 | [0.3909, 0.3984, 0.5571] | 127378 | 18 | 25 |
| extra/video/xt_short.mp4 | video | 2046 | 0.3714 | [0.3665, 0.3714, 0.6223] | 693 | 1 | 0 |
| extra/pdf/xt_large.pdf | pdf | 736205 | 0.1553 | [0.1455, 0.1553, 0.1989] | 91851 | 120 | 0 |
| xlsx/microsoft_sample.xlsx | xlsx | 83418 | 0.1361 | [0.1054, 0.1361, 0.6723] | 107252 | 1 | 1 |
| html/en_wikipedia.html | html | 332863 | 0.0922 | [0.0796, 0.0922, 0.1284] | 29906 | 14 | 7 |
| docx/calibre_demo.docx | docx | 1311881 | 0.0563 | [0.0541, 0.0563, 0.3352] | 10855 | 1 | 5 |
| extra/edge/docx_named_pdf.pdf | docx | 39862 | 0.0523 | [0.0499, 0.0523, 0.1948] | 713 | 1 | 1 |
| extra/docx/xt_rich.docx | docx | 39862 | 0.0189 | [0.0168, 0.0189, 0.02] | 700 | 1 | 1 |
| extra/xlsx/xt_formula_cached.xlsx | xlsx | 6798 | 0.0184 | [0.0154, 0.0184, 0.0878] | 488 | 1 | 1 |
| extra/edge/pdf_named_docx.docx | pdf | 160618 | 0.0177 | [0.0137, 0.0177, 0.0444] | 906 | 3 | 0 |
| extra/pptx/xt_deck.pptx | pptx | 35869 | 0.0137 | [0.0124, 0.0137, 0.0183] | 611 | 4 | 1 |
| pptx/poi_SampleShow.pptx | pptx | 39083 | 0.0117 | [0.0102, 0.0117, 0.3233] | 774 | 2 | 0 |
| extra/xlsx/xt_workbook.xlsx | xlsx | 6252 | 0.0109 | [0.0092, 0.0109, 0.0119] | 773 | 3 | 3 |
| pptx/pythonpptx_test.pptx | pptx | 37859 | 0.0096 | [0.0089, 0.0096, 0.0103] | 415 | 1 | 0 |
| extra/edge/no_extension | text | 71 | 0.0096 | [0.0095, 0.0096, 0.0098] | 373 | 1 | 0 |
| extra/pdf/xt_ruled_table.pdf | pdf | 134971 | 0.0091 | [0.0088, 0.0091, 0.0182] | 635 | 1 | 1 |
| extra/xlsx/xt_formula_raw.xlsx | xlsx | 5027 | 0.0071 | [0.0069, 0.0071, 0.0081] | 515 | 1 | 1 |
| extra/edge/empty.txt | text | 0 | 0.0071 | [0.007, 0.0071, 0.0081] | 310 | 1 | 0 |
| extra/edge/unsupported.xyz | text | 50 | 0.0058 | [0.0038, 0.0058, 0.0091] | 354 | 1 | 0 |
| extra/pdf/xt_bookmarked.pdf | pdf | 147397 | 0.0057 | [0.0049, 0.0057, 0.0059] | 835 | 6 | 0 |
| extra/pdf/xt_rotated.pdf | pdf | 128439 | 0.0052 | [0.0043, 0.0052, 0.0062] | 381 | 1 | 0 |
| extra/pdf/xt_cjk_mixed.pdf | pdf | 160618 | 0.005 | [0.0049, 0.005, 0.007] | 902 | 3 | 0 |
| extra/epub/xt_book.epub | epub | 2280 | 0.0049 | [0.0048, 0.0049, 0.0054] | 478 | 2 | 0 |
| extra/pdf/xt_borderless_table.pdf | pdf | 133950 | 0.0042 | [0.0038, 0.0042, 0.0057] | 501 | 1 | 0 |
| pdf/en_dummy.pdf | pdf | 13264 | 0.0036 | [0.0032, 0.0036, 0.156] | 366 | 1 | 0 |
| extra/html/xt_noisy.html | html | 800 | 0.0036 | [0.0035, 0.0036, 0.0039] | 573 | 2 | 1 |
| extra/csv/xt_gbk.csv | csv | 101 | 0.003 | [0.0025, 0.003, 0.0086] | 506 | 1 | 1 |
| extra/csv/xt_comma.csv | csv | 119 | 0.0027 | [0.0026, 0.0027, 0.0046] | 508 | 1 | 1 |
| extra/csv/xt_semicolon.csv | csv | 119 | 0.0027 | [0.0024, 0.0027, 0.0027] | 497 | 1 | 1 |
| extra/md/xt_doc.md | markdown | 323 | 0.0027 | [0.0024, 0.0027, 0.0028] | 544 | 1 | 0 |
| extra/csv/xt_tab.tsv | csv | 119 | 0.0026 | [0.0025, 0.0026, 0.0027] | 494 | 1 | 1 |
| extra/csv/xt_bom.csv | csv | 119 | 0.0025 | [0.0025, 0.0025, 0.0026] | 508 | 1 | 1 |
| extra/text/xt_code.py | text | 184 | 0.0024 | [0.0024, 0.0024, 0.0026] | 483 | 1 | 0 |
| extra/text/xt_data.json | text | 62 | 0.0024 | [0.0024, 0.0024, 0.0025] | 423 | 1 | 0 |
| extra/text/xt_log.txt | text | 125 | 0.0023 | [0.0022, 0.0023, 0.0025] | 442 | 1 | 0 |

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
| pdf/en_arxiv_attention.pdf | pdf | 1.0 | 0.8979 | 0.9831 | True |  |  |
| pdf/zh_wiki_microsoft.pdf | pdf | 1.0 | 0.9445 | 0.9818 | True |  |  |
| pdf/zh_wiki_python.pdf | pdf | 1.0 | 0.9675 | 0.9632 | True |  |  |
| extra/pdf/xt_ruled_table.pdf | pdf | 1.0 | 0.5763 | 1.0 | True | True | True |
| extra/pdf/xt_borderless_table.pdf | pdf | 1.0 | 0.9444 | 1.0 | True | True | True |
| extra/pdf/xt_cjk_mixed.pdf | pdf | 1.0 | 0.9268 | 0.973 | True | True |  |
| extra/pdf/xt_bookmarked.pdf | pdf | 1.0 | 0.8519 | 0.88 | True | True |  |
| extra/pdf/xt_mixed_scan.pdf | pdf | 1.0 | 0.1852 | 0.7778 | True | True |  |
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
| pdf/en_dummy.pdf | default | 0.0052 | 366 | 0 |  |
| pdf/en_dummy.pdf | tables_off | 0.0037 | 365 | 0 | False |
| pdf/en_dummy.pdf | no_images | 0.0032 | 366 | 0 | True |
| pdf/en_dummy.pdf | tables_on | 0.0058 | 364 | 0 | False |
| pdf/en_paper_tracemonkey.pdf | default | 1.7298 | 92932 | 0 |  |
| pdf/en_paper_tracemonkey.pdf | tables_off | 0.2884 | 92931 | 0 | False |
| pdf/en_paper_tracemonkey.pdf | no_images | 1.5945 | 84061 | 0 | False |
| pdf/en_paper_tracemonkey.pdf | tables_on | 2.8422 | 92930 | 0 | False |
| pdf/en_arxiv_attention.pdf | default | 0.8647 | 48263 | 5 |  |
| pdf/en_arxiv_attention.pdf | tables_off | 0.3486 | 41368 | 0 | False |
| pdf/en_arxiv_attention.pdf | no_images | 0.8136 | 47964 | 5 | False |
| pdf/en_arxiv_attention.pdf | tables_on | 1.6018 | 48261 | 5 | False |
| pdf/zh_wiki_microsoft.pdf | default | 1.8196 | 52280 | 1 |  |
| pdf/zh_wiki_microsoft.pdf | tables_off | 3.7586 | 52087 | 0 | False |
| pdf/zh_wiki_microsoft.pdf | no_images | 4.5462 | 50403 | 1 | False |
| pdf/zh_wiki_microsoft.pdf | tables_on | 8.5627 | 52278 | 1 | False |
| pdf/zh_wiki_python.pdf | default | 6.5366 | 130055 | 9 |  |
| pdf/zh_wiki_python.pdf | tables_off | 1.8617 | 127570 | 0 | False |
| pdf/zh_wiki_python.pdf | no_images | 2.3317 | 129223 | 9 | False |
| pdf/zh_wiki_python.pdf | tables_on | 6.7533 | 130053 | 9 | False |
| extra/pdf/xt_ruled_table.pdf | default | 0.0089 | 635 | 1 |  |
| extra/pdf/xt_ruled_table.pdf | tables_off | 0.0042 | 495 | 0 | False |
| extra/pdf/xt_ruled_table.pdf | no_images | 0.0077 | 635 | 1 | True |
| extra/pdf/xt_ruled_table.pdf | tables_on | 0.0092 | 633 | 1 | False |
| extra/pdf/xt_borderless_table.pdf | default | 0.0039 | 501 | 0 |  |
| extra/pdf/xt_borderless_table.pdf | tables_off | 0.0051 | 500 | 0 | False |
| extra/pdf/xt_borderless_table.pdf | no_images | 0.0039 | 501 | 0 | True |
| extra/pdf/xt_borderless_table.pdf | tables_on | 0.0069 | 499 | 0 | False |
| extra/pdf/xt_cjk_mixed.pdf | default | 0.005 | 902 | 0 |  |
| extra/pdf/xt_cjk_mixed.pdf | tables_off | 0.005 | 901 | 0 | False |
| extra/pdf/xt_cjk_mixed.pdf | no_images | 0.0049 | 902 | 0 | True |
| extra/pdf/xt_cjk_mixed.pdf | tables_on | 0.015 | 900 | 0 | False |
| extra/pdf/xt_bookmarked.pdf | default | 0.0055 | 835 | 0 |  |
| extra/pdf/xt_bookmarked.pdf | tables_off | 0.0056 | 834 | 0 | False |
| extra/pdf/xt_bookmarked.pdf | no_images | 0.0053 | 835 | 0 | True |
| extra/pdf/xt_bookmarked.pdf | tables_on | 0.0129 | 833 | 0 | False |
| pdf/scanned_zh.pdf | default | 4.4226 | 556 | 0 |  |
| pdf/scanned_zh.pdf | tables_off | 4.211 | 555 | 0 | False |
| pdf/scanned_zh.pdf | no_images | 4.6996 | 450 | 0 | False |
| pdf/scanned_zh.pdf | tables_on | 4.4148 | 554 | 0 | False |
| pdf/scanned_en.pdf | default | 5.0152 | 916 | 0 |  |
| pdf/scanned_en.pdf | tables_off | 4.891 | 915 | 0 | False |
| pdf/scanned_en.pdf | no_images | 5.4483 | 811 | 0 | False |
| pdf/scanned_en.pdf | tables_on | 4.9582 | 914 | 0 | False |
| extra/pdf/xt_mixed_scan.pdf | default | 6.9468 | 779 | 0 |  |
| extra/pdf/xt_mixed_scan.pdf | tables_off | 7.1114 | 778 | 0 | False |
| extra/pdf/xt_mixed_scan.pdf | no_images | 7.1045 | 547 | 0 | False |
| extra/pdf/xt_mixed_scan.pdf | tables_on | 9.4704 | 777 | 0 | False |
| extra/pdf/xt_rotated.pdf | default | 0.007 | 381 | 0 |  |
| extra/pdf/xt_rotated.pdf | tables_off | 0.0052 | 380 | 0 | False |
| extra/pdf/xt_rotated.pdf | no_images | 0.005 | 381 | 0 | True |
| extra/pdf/xt_rotated.pdf | tables_on | 0.0087 | 379 | 0 | False |
| extra/pdf/xt_blank.pdf | default | 4.4226 | 397 | 0 |  |
| extra/pdf/xt_blank.pdf | tables_off | 4.5099 | 396 | 0 | False |
| extra/pdf/xt_blank.pdf | no_images | 5.1075 | 397 | 0 | True |
| extra/pdf/xt_blank.pdf | tables_on | 4.1245 | 395 | 0 | False |
| extra/pdf/xt_large.pdf | default | 0.1832 | 91851 | 0 |  |
| extra/pdf/xt_large.pdf | tables_off | 0.12 | 91850 | 0 | False |
| extra/pdf/xt_large.pdf | no_images | 0.1597 | 91851 | 0 | True |
| extra/pdf/xt_large.pdf | tables_on | 1.904 | 91849 | 0 | False |
| extra/pdf/xt_truncated.pdf | default | 6.8601 | 437 | 0 |  |
| extra/pdf/xt_truncated.pdf | tables_off | 7.8317 | 436 | 0 | False |
| extra/pdf/xt_truncated.pdf | no_images | 7.8286 | 437 | 0 | True |
| extra/pdf/xt_truncated.pdf | tables_on | 7.8975 | 435 | 0 | False |
| extra/edge/pdf_named_docx.docx | default | 0.0068 | 906 | 0 |  |
| extra/edge/pdf_named_docx.docx | tables_off | 0.0061 | 905 | 0 | False |
| extra/edge/pdf_named_docx.docx | no_images | 0.0064 | 906 | 0 | True |
| extra/edge/pdf_named_docx.docx | tables_on | 0.0156 | 904 | 0 | False |

## CLI 端到端
| sample | kind | cli_s | chars |
| --- | --- | --- | --- |
| docx/calibre_demo.docx | docx | 0.7383 | 10855 |
| pptx/poi_SampleShow.pptx | pptx | 0.6281 | 774 |
| pptx/pythonpptx_test.pptx | pptx | 0.8622 | 415 |
| xlsx/microsoft_sample.xlsx | xlsx | 1.2342 | 107252 |
| pdf/en_dummy.pdf | pdf | 0.5274 | 366 |
| pdf/en_paper_tracemonkey.pdf | pdf | 2.2852 | 92932 |
| pdf/en_arxiv_attention.pdf | pdf | 1.4965 | 48263 |
| pdf/zh_wiki_microsoft.pdf | pdf | 2.2604 | 52280 |
| pdf/zh_wiki_python.pdf | pdf | 2.8808 | 130055 |
| images/zh_easyocr_chinese.jpg | image | 5.5943 | 412 |
| images/en_easyocr_english.png | image | 5.1086 | 775 |
| images/en_tessdoc_eurotext.png | image | 4.7603 | 826 |
| audio/zh_funasr_example.wav | audio | 35.6898 | 440 |
| audio/en_jfk.flac | audio | 27.6006 | 608 |
| video/big_buck_bunny.mp4 | video | 6.8254 | 1651 |
| html/zh_wikipedia.html | html | 1.1187 | 127378 |
| html/en_wikipedia.html | html | 0.7072 | 29906 |
| extra/pdf/xt_ruled_table.pdf | pdf | 0.7377 | 635 |
| extra/pdf/xt_borderless_table.pdf | pdf | 0.639 | 501 |
| extra/pdf/xt_cjk_mixed.pdf | pdf | 0.4766 | 902 |
| extra/pdf/xt_bookmarked.pdf | pdf | 0.5055 | 835 |
| pdf/scanned_zh.pdf | pdf | 5.5058 | 556 |
| pdf/scanned_en.pdf | pdf | 5.7333 | 916 |
| extra/pdf/xt_mixed_scan.pdf | pdf | 7.3219 | 779 |
| extra/pdf/xt_rotated.pdf | pdf | 0.6268 | 381 |
| extra/pdf/xt_blank.pdf | pdf | 4.1428 | 397 |
| extra/pdf/xt_large.pdf | pdf | 0.6296 | 91851 |
| extra/pdf/xt_truncated.pdf | pdf | 7.3659 | 1469 |
| extra/docx/xt_rich.docx | docx | 0.7469 | 700 |
| extra/pptx/xt_deck.pptx | pptx | 0.9297 | 611 |
| extra/xlsx/xt_workbook.xlsx | xlsx | 1.1759 | 773 |
| extra/xlsx/xt_formula_raw.xlsx | xlsx | 1.3256 | 515 |
| extra/xlsx/xt_large.xlsx | xlsx | 3.7597 | 982017 |
| extra/csv/xt_comma.csv | csv | 0.5473 | 508 |
| extra/csv/xt_semicolon.csv | csv | 0.4961 | 497 |
| extra/csv/xt_tab.tsv | csv | 0.5846 | 494 |
| extra/csv/xt_bom.csv | csv | 0.5158 | 508 |
| extra/csv/xt_gbk.csv | csv | 0.4859 | 506 |
| extra/html/xt_noisy.html | html | 0.7094 | 573 |
| extra/md/xt_doc.md | markdown | 0.5884 | 544 |
| extra/text/xt_code.py | text | 0.6947 | 483 |
| extra/text/xt_data.json | text | 0.3924 | 423 |
| extra/text/xt_log.txt | text | 0.5182 | 442 |
| extra/epub/xt_book.epub | epub | 0.692 | 478 |
| extra/images/xt_ocr_simple.png | image | 5.0504 | 425 |
| extra/images/xt_ocr_dense_zh.png | image | 5.7848 | 518 |
| extra/images/xt_ocr_rotated.png | image | 4.0156 | 419 |
| extra/audio/xt_zh_mp3.mp3 | audio | 21.5292 | 494 |
| extra/audio/xt_en_noisy.wav | audio | 14.1794 | 572 |
| extra/audio/xt_silence.wav | audio | 5.2254 | 396 |
| extra/audio/xt_long_zh.wav | audio | 32.6659 | 546 |
| extra/video/xt_speech.mp4 | video | 34.4776 | 1082 |
| extra/video/xt_short.mp4 | video | 1.2496 | 693 |
| extra/edge/docx_named_pdf.pdf | docx | 0.3796 | 705 |
| extra/edge/pdf_named_docx.docx | pdf | 0.4344 | 905 |
| extra/edge/no_extension | text | 0.4545 | 373 |
| extra/edge/empty.txt | text | 0.4817 | 310 |
| extra/edge/unsupported.xyz | text | 0.5353 | 354 |
| extra/dirs/mixed | collection | 0.6558 | 4591 |
| extra/xlsx/xt_formula_cached.xlsx | xlsx | 1.2529 | 488 |

## 输出格式
| sample | kind | md_s | text_s | json_s | md_words_missing_in_json | json_words_missing_in_md |
| --- | --- | --- | --- | --- | --- | --- |
| docx/calibre_demo.docx | docx | 0.0739 | 0.0653 | 0.0648 | 12 | 0 |
| xlsx/microsoft_sample.xlsx | xlsx | 0.1665 | 0.1369 | 0.1806 | 2 | 0 |
| pdf/en_dummy.pdf | pdf | 0.0043 | 0.0033 | 0.004 | 2 | 0 |
| pdf/en_paper_tracemonkey.pdf | pdf | 1.7649 | 1.5743 | 1.6524 | 87 | 0 |
| pdf/en_arxiv_attention.pdf | pdf | 0.9631 | 0.8805 | 0.8815 | 11 | 0 |
| pdf/zh_wiki_microsoft.pdf | pdf | 1.8248 | 1.7987 | 1.8464 | 24 | 0 |
| pdf/zh_wiki_python.pdf | pdf | 2.4825 | 2.5218 | 2.5088 | 14 | 0 |
| html/zh_wikipedia.html | html | 0.4173 | 0.4324 | 0.4078 | 1 | 0 |
| html/en_wikipedia.html | html | 0.0929 | 0.1328 | 0.0796 | 1 | 0 |
| extra/pdf/xt_ruled_table.pdf | pdf | 0.0119 | 0.0088 | 0.0089 | 1 | 0 |
| extra/pdf/xt_borderless_table.pdf | pdf | 0.0047 | 0.0039 | 0.0042 | 1 | 0 |
| extra/pdf/xt_cjk_mixed.pdf | pdf | 0.005 | 0.0046 | 0.0049 | 2 | 0 |
| extra/pdf/xt_bookmarked.pdf | pdf | 0.0057 | 0.0049 | 0.0052 | 1 | 0 |
| pdf/scanned_zh.pdf | pdf | 4.3924 | 4.6802 | 4.8555 | 14 | 0 |
| pdf/scanned_en.pdf | pdf | 5.9749 | 5.4436 | 5.1881 | 14 | 0 |
| extra/pdf/xt_mixed_scan.pdf | pdf | 8.1106 | 7.1016 | 7.14 | 16 | 0 |
| extra/pdf/xt_rotated.pdf | pdf | 0.0049 | 0.0042 | 0.0049 | 2 | 0 |
| extra/pdf/xt_blank.pdf | pdf | 3.6844 | 3.8905 | 3.6148 | 0 | 0 |
| extra/pdf/xt_large.pdf | pdf | 0.3121 | 0.3591 | 0.3492 | 0 | 0 |
| extra/pdf/xt_truncated.pdf | pdf | 12.9997 | 22.3717 | 19.7065 | 0 | 0 |
| extra/docx/xt_rich.docx | docx | 0.0625 | 0.0405 | 0.034 | 13 | 0 |
| extra/xlsx/xt_workbook.xlsx | xlsx | 0.0473 | 0.0204 | 0.0234 | 4 | 0 |
| extra/xlsx/xt_formula_raw.xlsx | xlsx | 0.0172 | 0.0156 | 0.0183 | 2 | 0 |
| extra/xlsx/xt_large.xlsx | xlsx | 5.148 | 6.2913 | 3.6691 | 2 | 0 |
| extra/html/xt_noisy.html | html | 0.0064 | 0.0039 | 0.0033 | 2 | 0 |
| extra/edge/docx_named_pdf.pdf | docx | 0.0195 | 0.0155 | 0.0165 | 14 | 0 |
| extra/edge/pdf_named_docx.docx | pdf | 0.0063 | 0.0054 | 0.0098 | 2 | 0 |
| extra/xlsx/xt_formula_cached.xlsx | xlsx | 0.0116 | 0.009 | 0.0102 | 2 | 0 |

## 预算与续读
| sample | budget | chunks | coverage | seconds | cursor_stuck |
| --- | --- | --- | --- | --- | --- |
| xlsx/microsoft_sample.xlsx | 3000 | 8 | 1.015 | 2.879 | False |
| xlsx/microsoft_sample.xlsx | 8000 | 3 | 1.004 | 1.056 | False |
| pdf/en_dummy.pdf | 3000 | 1 | 1.0 | 0.012 | False |
| pdf/en_dummy.pdf | 8000 | 1 | 1.0 | 0.012 | False |
| pdf/en_paper_tracemonkey.pdf | 3000 | 8 | 1.001 | 29.688 | False |
| pdf/en_paper_tracemonkey.pdf | 8000 | 3 | 1.0 | 9.735 | False |
| pdf/en_arxiv_attention.pdf | 3000 | 4 | 1.001 | 3.859 | False |
| pdf/en_arxiv_attention.pdf | 8000 | 2 | 1.0 | 1.861 | False |
| pdf/zh_wiki_microsoft.pdf | 3000 | 8 | 1.001 | 17.152 | False |
| pdf/zh_wiki_microsoft.pdf | 8000 | 3 | 1.0 | 5.544 | False |
| pdf/zh_wiki_python.pdf | 3000 | 18 | 1.002 | 48.41 | False |
| pdf/zh_wiki_python.pdf | 8000 | 7 | 1.004 | 25.393 | False |
| extra/pdf/xt_ruled_table.pdf | 3000 | 1 | 1.0 | 0.015 | False |
| extra/pdf/xt_ruled_table.pdf | 8000 | 1 | 1.0 | 0.015 | False |
| extra/pdf/xt_borderless_table.pdf | 3000 | 1 | 1.0 | 0.006 | False |
| extra/pdf/xt_borderless_table.pdf | 8000 | 1 | 1.0 | 0.007 | False |
| extra/pdf/xt_cjk_mixed.pdf | 3000 | 1 | 1.0 | 0.009 | False |
| extra/pdf/xt_cjk_mixed.pdf | 8000 | 1 | 1.0 | 0.007 | False |
| extra/pdf/xt_bookmarked.pdf | 3000 | 1 | 1.0 | 0.006 | False |
| extra/pdf/xt_bookmarked.pdf | 8000 | 1 | 1.0 | 0.008 | False |
| pdf/scanned_zh.pdf | 3000 | 1 | 1.0 | 6.24 | False |
| pdf/scanned_zh.pdf | 8000 | 1 | 1.0 | 5.472 | False |
| pdf/scanned_en.pdf | 3000 | 1 | 1.0 | 7.204 | False |
| pdf/scanned_en.pdf | 8000 | 1 | 1.0 | 7.065 | False |
| extra/pdf/xt_mixed_scan.pdf | 3000 | 1 | 1.0 | 8.426 | False |
| extra/pdf/xt_mixed_scan.pdf | 8000 | 1 | 1.0 | 9.091 | False |
| extra/pdf/xt_rotated.pdf | 3000 | 1 | 1.0 | 0.008 | False |
| extra/pdf/xt_rotated.pdf | 8000 | 1 | 1.0 | 0.006 | False |
| extra/pdf/xt_blank.pdf | 3000 | 1 | 1.0 | 3.982 | False |
| extra/pdf/xt_blank.pdf | 8000 | 1 | 1.0 | 4.102 | False |
| extra/pdf/xt_large.pdf | 3000 | 24 | 1.003 | 6.011 | False |
| extra/pdf/xt_large.pdf | 8000 | 9 | 1.001 | 2.846 | False |
| extra/pdf/xt_truncated.pdf | 3000 | 1 | 1.0 | 8.132 | False |
| extra/pdf/xt_truncated.pdf | 8000 | 1 | 1.0 | 8.001 | False |
| extra/xlsx/xt_workbook.xlsx | 3000 | 1 | 1.0 | 0.014 | False |
| extra/xlsx/xt_workbook.xlsx | 8000 | 1 | 1.0 | 0.02 | False |
| extra/xlsx/xt_formula_raw.xlsx | 3000 | 1 | 1.0 | 0.01 | False |
| extra/xlsx/xt_formula_raw.xlsx | 8000 | 1 | 1.0 | 0.011 | False |
| extra/xlsx/xt_large.xlsx | 3000 | 76 | 1.058 | 196.904 | False |
| extra/xlsx/xt_large.xlsx | 8000 | 28 | 1.021 | 94.858 | False |
| extra/edge/pdf_named_docx.docx | 3000 | 1 | 1.0 | 0.005 | False |
| extra/edge/pdf_named_docx.docx | 8000 | 1 | 1.0 | 0.006 | False |
| extra/xlsx/xt_formula_cached.xlsx | 3000 | 1 | 1.0 | 0.009 | False |
| extra/xlsx/xt_formula_cached.xlsx | 8000 | 1 | 1.0 | 0.009 | False |

## 结构视图
| sample | full_chars | outline_chars | ratio | toc_entries | headings_expected | headings_actual |
| --- | --- | --- | --- | --- | --- | --- |
| docx/calibre_demo.docx | 9079 | 231 | 0.0254 | 16 | None | 16 |
| xlsx/microsoft_sample.xlsx | 82899 | 121 | 0.0015 | 1 | None | 0 |
| pdf/en_dummy.pdf | 14 | 14 | 1.0 | 1 | None | 0 |
| pdf/en_paper_tracemonkey.pdf | 83698 | 719 | 0.0086 | 20 | None | 16 |
| pdf/en_arxiv_attention.pdf | 42905 | 1100 | 0.0256 | 22 | None | 14 |
| pdf/zh_wiki_microsoft.pdf | 48289 | 1279 | 0.0265 | 41 | None | 36 |
| pdf/zh_wiki_python.pdf | 125556 | 3391 | 0.027 | 41 | None | 102 |
| extra/pdf/xt_ruled_table.pdf | 200 | 18 | 0.09 | 1 | None | 1 |
| extra/pdf/xt_borderless_table.pdf | 123 | 18 | 0.1463 | 1 | None | 1 |
| extra/pdf/xt_cjk_mixed.pdf | 463 | 20 | 0.0432 | 3 | 3 | 3 |
| extra/pdf/xt_bookmarked.pdf | 269 | 53 | 0.197 | 6 | 6 | 6 |
| pdf/scanned_zh.pdf | 40 | 3 | 0.075 | 1 | None | 0 |
| pdf/scanned_en.pdf | 359 | 42 | 0.117 | 1 | None | 0 |
| extra/pdf/xt_mixed_scan.pdf | 65 | 11 | 0.1692 | 4 | None | 2 |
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
| pdf/en_arxiv_attention.pdf | Transformer |  | 29 | 1.7959 |  |
| pdf/zh_wiki_microsoft.pdf | \d{4}-\d{2}-\d{2} |  | 186 | 3.6744 |  |
| pdf/zh_wiki_python.pdf | Transformer |  | 2 | 2.5463 |  |
| pdf/zh_wiki_python.pdf | \d{4}-\d{2}-\d{2} |  | 512 | 2.4334 |  |
| html/zh_wikipedia.html | Transformer |  | 2 | 0.4258 |  |
| html/zh_wikipedia.html | \d{4}-\d{2}-\d{2} |  | 268 | 0.4643 |  |
| html/en_wikipedia.html | \d{4}-\d{2}-\d{2} |  | 4 | 0.0804 |  |
| extra/pdf/xt_ruled_table.pdf | \d{4}-\d{2}-\d{2} |  | 6 | 0.0133 |  |
| extra/pdf/xt_borderless_table.pdf | \d{4}-\d{2}-\d{2} |  | 3 | 0.0057 |  |
| extra/pdf/xt_cjk_mixed.pdf | 第一章 |  | 1 | 0.0083 |  |
| extra/pdf/xt_cjk_mixed.pdf | \d{4}-\d{2}-\d{2} |  | 1 | 0.0079 |  |
| extra/pdf/xt_bookmarked.pdf | \d{4}-\d{2}-\d{2} |  | 1 | 0.007 |  |
| extra/docx/xt_rich.docx | \d{4}-\d{2}-\d{2} |  | 3 | 0.0257 |  |
| extra/edge/docx_named_pdf.pdf | \d{4}-\d{2}-\d{2} |  | 3 | 0.0263 |  |

## 缓存
| sample | cold_s | warm2_s | speedup | cache_warm | cache_changed |
| --- | --- | --- | --- | --- | --- |
| docx/calibre_demo.docx | 0.086 | 0.0045 | 19.1 | hit | hit |
| xlsx/microsoft_sample.xlsx | 0.1654 | 0.0055 | 30.0 | hit | hit |
| pdf/en_dummy.pdf | 0.0041 | 0.0025 | 1.6 | hit | miss |
| pdf/en_paper_tracemonkey.pdf | 1.7079 | 0.0049 | 349.9 | hit | miss |
| pdf/en_arxiv_attention.pdf | 0.975 | 0.0089 | 109.0 | hit | miss |
| pdf/zh_wiki_microsoft.pdf | 4.4053 | 0.0201 | 218.7 | hit | miss |
| pdf/zh_wiki_python.pdf | 6.314 | 0.0405 | 155.9 | hit | miss |
| extra/pdf/xt_ruled_table.pdf | 0.0105 | 0.0022 | 4.7 | hit | miss |
| extra/pdf/xt_borderless_table.pdf | 0.005 | 0.0027 | 1.8 | hit | miss |
| extra/pdf/xt_cjk_mixed.pdf | 0.0058 | 0.0022 | 2.6 | hit | miss |
| extra/pdf/xt_bookmarked.pdf | 0.0057 | 0.0023 | 2.5 | hit | miss |
| pdf/scanned_zh.pdf | 4.1493 | 0.003 | 1371.0 | hit | miss |
| pdf/scanned_en.pdf | 4.8911 | 0.0037 | 1314.2 | hit | miss |
| extra/pdf/xt_mixed_scan.pdf | 6.4385 | 0.0024 | 2659.2 | hit | miss |
| extra/pdf/xt_rotated.pdf | 0.0057 | 0.0024 | 2.4 | hit | miss |
| extra/pdf/xt_blank.pdf | 3.2942 | 0.0021 | 1571.2 | hit | miss |
| extra/pdf/xt_large.pdf | 0.1564 | 0.0095 | 16.4 | hit | miss |
| extra/pdf/xt_truncated.pdf | 6.9426 | 0.0029 | 2397.1 | hit | miss |
| extra/docx/xt_rich.docx | 0.0287 | 0.0044 | 6.5 | hit | hit |
| extra/xlsx/xt_workbook.xlsx | 0.02 | 0.0038 | 5.2 | hit | hit |
| extra/xlsx/xt_formula_raw.xlsx | 0.0129 | 0.0044 | 2.9 | hit | hit |
| extra/xlsx/xt_large.xlsx | 2.885 | 0.0182 | 158.6 | hit | hit |
| extra/edge/docx_named_pdf.pdf | 0.0242 | 0.0049 | 5.0 | hit | hit |
| extra/edge/pdf_named_docx.docx | 0.0108 | 0.0035 | 3.1 | hit | hit |
| extra/xlsx/xt_formula_cached.xlsx | 0.0192 | 0.0036 | 5.3 | hit | hit |

## 目录模式
| serial_s | parallel_s | speedup | same_text | file_count | skipped |
| --- | --- | --- | --- | --- | --- |
| 0.112 | 2.283 | 0.05 | True | 9 | 3 |

## OCR / ASR
| sample | kind | seconds | char_f1 | cer | hyp_preview |
| --- | --- | --- | --- | --- | --- |
| pdf/scanned_zh.pdf | pdf | 5.147 | 1.0 |  | 愚园路
西
东
315
309
W
Yuyuan Rd.
E |
| pdf/scanned_en.pdf | pdf | 4.061 | 1.0 |  | Reduce your risk of coronavirus infection:
Clean hands with soap and water
or alcohol-based hand rub
Cover nose and mout |
| extra/images/xt_ocr_simple.png | image | 3.407 | 1.0 |  | 订单编号 A-2024-0018
金额1,234.00 |
| extra/images/xt_ocr_dense_zh.png | image | 4.274 | 1.0 |  | 这是一段用于测试中文光学字符识别的密集文字，包含数字2024 与标点符号，用来检验识别准确率。
第二行同样包含一些关键数字 56,780.50 和日期 2024-01-15。 |
| extra/images/xt_ocr_rotated.png | image | 3.042 | 1.0 |  | 旋转的 OCR 样图 ROTATED |
| extra/audio/xt_zh_mp3.mp3 | audio | 20.508 |  | 0.05 | 欢迎大家来体验达摩院推出的语音识别模型 |
| extra/audio/xt_en_noisy.wav | audio | 13.655 |  | 0.0435 | And so, my fellow Americans, ask not what your country can do for you. Ask what you can do for your country. |
| extra/audio/xt_silence.wav | audio | 4.5 |  |  |  |
| extra/audio/xt_long_zh.wav | audio | 29.615 |  | 0.05 | 欢迎大家来体验达摩院推出的语音识别模型欢迎大家来体验达摩院推出的语音识别模型欢迎大家来体验达摩院推出的语音识别模型欢迎大家来体验达摩院推出的语音识别模型欢迎大家来体验达摩院推出的语音识别模型 |
| extra/video/xt_speech.mp4 | video | 21.571 |  | 0.05 | 欢迎大家来体验达摩院推出的语音识别模型 |

## 边界与错误
| sample | ok | seconds | message |
| --- | --- | --- | --- |
| extra/pdf/xt_encrypted.pdf | True | 0.025 | ValueError: document closed or encrypted |
| extra/edge/corrupt.bin | True | 0.004 | DocechoError: 暂不支持的文件类型: unknown（.bin） |

## MCP
| tools | count | ok | startup_s |
| --- | --- | --- | --- |
| ['read'] | 1 | True | 3.159 |

