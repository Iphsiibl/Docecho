# 基准对比

- 基线：`baseline`
- 对比：`tuned`

### detect（61 项可比）
| 样本 | seconds |
| --- | --- |
| html/zh_wikipedia.html | 0.000→0.155 (+0.155s) |

### parse（60 项可比）
| 样本 | median_s | token_recall | token_precision | shingle_recall | must_contain_ok | sections_ok | tables_ok |
| --- | --- | --- | --- | --- | --- | --- | --- |
| audio/zh_funasr_example.wav | 18.057→22.589 (+4.532s) | True |
| extra/audio/xt_en_noisy.wav | 6.852→8.947 (+2.095s) | True |
| extra/audio/xt_long_zh.wav | 39.289→40.069 (+0.780s) | True |
| extra/audio/xt_zh_mp3.mp3 | 23.608→19.012 (-4.596s) | True |
| extra/dirs/mixed | 1.413→0.079 (-1.334s) | True |
| extra/images/xt_ocr_dense_zh.png | 6.547→4.583 (-1.964s) | True |
| extra/images/xt_ocr_rotated.png | 4.511→3.170 (-1.341s) | True |
| extra/images/xt_ocr_simple.png | 3.560→3.200 (-0.360s) | True |
| extra/pdf/xt_blank.pdf | 2.966→0.005 (-2.960s) | True | False |
| extra/pdf/xt_mixed_scan.pdf | 6.358→6.131 (-0.227s) | 1.0000→1.0000 | 0.1852→0.1389 (-0.0463) | 0.7778→0.7778 | True | True |
| extra/pdf/xt_ruled_table.pdf | 0.009→0.009 | 1.0000→1.0000 | 0.5763→0.9444 (+0.3681) | 1.0000→0.9464 (-0.0536) | True | True | True |
| extra/pdf/xt_truncated.pdf | 6.378→0.006 (-6.373s) | True |
| extra/video/xt_speech.mp4 | 25.474→24.913 (-0.561s) | True |
| extra/xlsx/xt_large.xlsx | 2.138→1.081 (-1.056s) | 1.0000→1.0000 | 1.0000→1.0000 | 1.0000→1.0000 | True | True |
| images/en_easyocr_english.png | 3.176→2.916 (-0.260s) | True |
| pdf/en_arxiv_attention.pdf | 0.773→0.793 | 1.0000→1.0000 | 0.8979→0.9427 (+0.0448) | 0.9831→0.9771 (-0.0060) | True |
| pdf/en_paper_tracemonkey.pdf | 1.454→2.709 (+1.255s) | 1.0000→1.0000 | 0.8956→0.8956 | 0.9783→0.9783 | True |
| pdf/scanned_en.pdf | 4.556→4.187 (-0.369s) | True | True |
| pdf/scanned_zh.pdf | 4.142→3.872 (-0.270s) | True | True |
| pdf/zh_wiki_python.pdf | 2.159→2.185 | 1.0000→1.0000 | 0.9675→0.9816 (+0.0141) | 0.9632→0.9631 | True |
| video/big_buck_bunny.mp4 | 5.705→5.355 (-0.349s) | True |

### cli（60 项可比）
| 样本 | cli_s |
| --- | --- |
| audio/en_jfk.flac | 27.601→0.318 (-27.282s) |
| audio/zh_funasr_example.wav | 35.690→0.319 (-35.371s) |
| extra/audio/xt_en_noisy.wav | 14.179→0.304 (-13.875s) |
| extra/audio/xt_long_zh.wav | 32.666→0.323 (-32.343s) |
| extra/audio/xt_silence.wav | 5.225→0.299 (-4.926s) |
| extra/audio/xt_zh_mp3.mp3 | 21.529→0.362 (-21.167s) |
| extra/csv/xt_bom.csv | 0.516→0.334 (-0.182s) |
| extra/csv/xt_comma.csv | 0.547→0.316 (-0.231s) |
| extra/csv/xt_gbk.csv | 0.486→0.332 (-0.154s) |
| extra/csv/xt_semicolon.csv | 0.496→0.289 (-0.207s) |
| extra/csv/xt_tab.tsv | 0.585→0.322 (-0.262s) |
| extra/dirs/mixed | 0.656→0.336 (-0.319s) |
| extra/docx/xt_rich.docx | 0.747→0.359 (-0.388s) |
| extra/edge/unsupported.xyz | 0.535→0.296 (-0.240s) |
| extra/epub/xt_book.epub | 0.692→0.459 (-0.233s) |
| extra/html/xt_noisy.html | 0.709→0.306 (-0.403s) |
| extra/images/xt_ocr_dense_zh.png | 5.785→0.314 (-5.470s) |
| extra/images/xt_ocr_rotated.png | 4.016→0.333 (-3.682s) |
| extra/images/xt_ocr_simple.png | 5.050→0.322 (-4.728s) |
| extra/md/xt_doc.md | 0.588→0.310 (-0.278s) |
| extra/pdf/xt_blank.pdf | 4.143→0.342 (-3.801s) |
| extra/pdf/xt_borderless_table.pdf | 0.639→0.335 (-0.304s) |
| extra/pdf/xt_large.pdf | 0.630→0.337 (-0.292s) |
| extra/pdf/xt_mixed_scan.pdf | 7.322→0.334 (-6.988s) |
| extra/pdf/xt_rotated.pdf | 0.627→0.335 (-0.292s) |
| extra/pdf/xt_ruled_table.pdf | 0.738→0.349 (-0.389s) |
| extra/pdf/xt_truncated.pdf | 7.366→0.360 (-7.005s) |
| extra/pptx/xt_deck.pptx | 0.930→0.337 (-0.593s) |
| extra/text/xt_code.py | 0.695→0.320 (-0.374s) |
| extra/text/xt_log.txt | 0.518→0.307 (-0.211s) |
| extra/video/xt_short.mp4 | 1.250→0.297 (-0.952s) |
| extra/video/xt_speech.mp4 | 34.478→0.305 (-34.172s) |
| extra/xlsx/xt_formula_cached.xlsx | 1.253→0.304 (-0.949s) |
| extra/xlsx/xt_formula_raw.xlsx | 1.326→0.418 (-0.908s) |
| extra/xlsx/xt_large.xlsx | 3.760→0.362 (-3.398s) |
| extra/xlsx/xt_workbook.xlsx | 1.176→0.392 (-0.783s) |
| html/en_wikipedia.html | 0.707→0.412 (-0.295s) |
| html/zh_wikipedia.html | 1.119→0.453 (-0.666s) |
| images/en_easyocr_english.png | 5.109→0.326 (-4.782s) |
| images/en_tessdoc_eurotext.png | 4.760→0.388 (-4.373s) |
| images/zh_easyocr_chinese.jpg | 5.594→0.424 (-5.170s) |
| pdf/en_arxiv_attention.pdf | 1.496→0.341 (-1.155s) |
| pdf/en_dummy.pdf | 0.527→0.309 (-0.218s) |
| pdf/en_paper_tracemonkey.pdf | 2.285→0.377 (-1.908s) |
| pdf/scanned_en.pdf | 5.733→0.382 (-5.351s) |
| pdf/scanned_zh.pdf | 5.506→0.358 (-5.148s) |
| pdf/zh_wiki_microsoft.pdf | 2.260→0.341 (-1.920s) |
| pdf/zh_wiki_python.pdf | 2.881→0.367 (-2.514s) |
| pptx/poi_SampleShow.pptx | 0.628→0.325 (-0.303s) |
| pptx/pythonpptx_test.pptx | 0.862→0.318 (-0.544s) |
| video/big_buck_bunny.mp4 | 6.825→0.342 (-6.484s) |
| xlsx/microsoft_sample.xlsx | 1.234→0.399 (-0.835s) |

### pdf_options（17 项可比）
| 样本 | median_s | same_as_default |
| --- | --- | --- |
| extra/pdf/xt_blank.pdf | 4.125→0.007 (-4.118s) | False |
| extra/pdf/xt_mixed_scan.pdf | 9.470→6.556 (-2.914s) | False |
| extra/pdf/xt_truncated.pdf | 7.897→0.009 (-7.889s) | False |
| pdf/en_paper_tracemonkey.pdf | 2.842→2.599 (-0.243s) | False |
| pdf/scanned_en.pdf | 4.958→4.463 (-0.495s) | False |
| pdf/scanned_zh.pdf | 4.415→4.025 (-0.390s) | False |
| pdf/zh_wiki_microsoft.pdf | 8.563→3.121 (-5.442s) | False |

### render（28 项可比）
| 样本 | md_s | json_s | text_s |
| --- | --- | --- | --- |
| extra/pdf/xt_blank.pdf | 3.684→0.005 (-3.679s) | 3.615→0.006 (-3.609s) | 3.890→0.005 (-3.885s) |
| extra/pdf/xt_large.pdf | 0.312→0.158 (-0.154s) | 0.349→0.159 (-0.190s) | 0.359→0.157 (-0.202s) |
| extra/pdf/xt_mixed_scan.pdf | 8.111→6.091 (-2.020s) | 7.140→5.634 (-1.506s) | 7.102→6.109 (-0.993s) |
| extra/pdf/xt_truncated.pdf | 13.000→0.007 (-12.992s) | 19.706→0.006 (-19.700s) | 22.372→0.006 (-22.365s) |
| extra/xlsx/xt_large.xlsx | 5.148→1.087 (-4.061s) | 3.669→1.163 (-2.506s) | 6.291→1.168 (-5.123s) |
| pdf/scanned_en.pdf | 5.975→4.422 (-1.553s) | 5.188→4.250 (-0.938s) | 5.444→4.202 (-1.242s) |
| pdf/scanned_zh.pdf | 4.392→3.691 (-0.702s) | 4.856→3.751 (-1.104s) | 4.680→3.897 (-0.784s) |

### budget（22 项可比）
| 样本 | seconds | coverage |
| --- | --- | --- |
| extra/pdf/xt_blank.pdf | 4.102→0.006 (-4.096s) | 1.0000→1.0000 |
| extra/pdf/xt_large.pdf | 2.846→1.329 (-1.517s) | 1.0010→1.0010 |
| extra/pdf/xt_mixed_scan.pdf | 9.091→6.293 (-2.798s) | 1.0000→1.0000 |
| extra/pdf/xt_truncated.pdf | 8.001→0.006 (-7.995s) | 1.0000→1.0000 |
| extra/xlsx/xt_large.xlsx | 94.858→30.120 (-64.738s) | 1.0210→1.0210 |
| pdf/en_paper_tracemonkey.pdf | 9.735→4.689 (-5.046s) | 1.0000→1.0000 |
| pdf/scanned_en.pdf | 7.065→4.126 (-2.939s) | 1.0000→1.0000 |
| pdf/scanned_zh.pdf | 5.472→3.628 (-1.844s) | 1.0000→1.0000 |
| pdf/zh_wiki_microsoft.pdf | 5.544→5.163 (-0.381s) | 1.0000→1.0000 |
| pdf/zh_wiki_python.pdf | 25.393→16.533 (-8.860s) | 1.0040→1.0000 (-0.0040) |
| xlsx/microsoft_sample.xlsx | 1.056→0.272 (-0.784s) | 1.0040→1.0040 |

### outline（25 项可比）
| 样本 |  |
| --- |
| （无明显变化） |

### search（11 项可比）
| 样本 | seconds | occurrence_ratio |
| --- | --- | --- |
| extra/pdf/xt_ruled_table.pdf | 0.013→0.011 | 2.0000→1.0000 (-1.0000) |
| pdf/en_arxiv_attention.pdf | 1.796→0.913 (-0.883s) | 1.0710→1.0000 (-0.0710) |
| pdf/zh_wiki_microsoft.pdf | 3.674→1.755 (-1.919s) | 1.0000→1.0000 |

### cache（25 项可比）
| 样本 | cold_s | warm2_s |
| --- | --- | --- |
| extra/pdf/xt_blank.pdf | 3.294→0.005 (-3.289s) | 0.002→0.002 |
| extra/pdf/xt_mixed_scan.pdf | 6.439→6.196 (-0.242s) | 0.002→0.002 |
| extra/pdf/xt_truncated.pdf | 6.943→0.007 (-6.935s) | 0.003→0.002 |
| extra/xlsx/xt_large.xlsx | 2.885→1.035 (-1.850s) | 0.018→0.011 |
| pdf/en_paper_tracemonkey.pdf | 1.708→1.501 (-0.207s) | 0.005→0.004 |
| pdf/scanned_zh.pdf | 4.149→4.526 (+0.377s) | 0.003→0.003 |
| pdf/zh_wiki_microsoft.pdf | 4.405→1.723 (-2.683s) | 0.020→0.007 |
| pdf/zh_wiki_python.pdf | 6.314→2.373 (-3.942s) | 0.041→0.011 |

### collection（1 项可比）
| 样本 | serial_s | parallel_s | same_text |
| --- | --- | --- | --- |
| extra/dirs/mixed | 0.112→0.070 | 2.283→0.137 (-2.146s) | True |

### av（10 项可比）
| 样本 | seconds | char_f1 | char_recall | char_precision | cer |
| --- | --- | --- | --- | --- | --- |
| extra/audio/xt_en_noisy.wav | 13.655→12.787 (-0.868s) | 0.0435→0.0435 |
| extra/audio/xt_long_zh.wav | 29.615→29.422 (-0.193s) | 0.0500→0.0500 |
| extra/audio/xt_silence.wav | 4.500→4.168 (-0.332s) |
| extra/audio/xt_zh_mp3.mp3 | 20.508→20.975 (+0.467s) | 0.0500→0.0500 |
| extra/images/xt_ocr_simple.png | 3.407→3.255 (-0.152s) | 1.0000→1.0000 | 1.0000→1.0000 | 1.0000→1.0000 |
| pdf/scanned_zh.pdf | 5.147→4.265 (-0.882s) | 1.0000→1.0000 | 1.0000→1.0000 | 1.0000→1.0000 |

### errors（2 项可比）
| 样本 | seconds |
| --- | --- |
| （无明显变化） | |

### mcp（0 项可比）
| 样本 |  |
| --- |
| （无明显变化） |

## 退化清单（必须为空，或逐条说明理由）

- ⚠️ detect/html/zh_wikipedia.html: seconds 慢了 +0.155s
- ⚠️ parse/audio/zh_funasr_example.wav: median_s 慢了 +4.532s
- ⚠️ parse/extra/audio/xt_en_noisy.wav: median_s 慢了 +2.095s
- ⚠️ parse/extra/audio/xt_long_zh.wav: median_s 慢了 +0.780s
- ⚠️ parse/extra/pdf/xt_mixed_scan.pdf: token_precision 下降 -0.0463
- ⚠️ parse/extra/pdf/xt_ruled_table.pdf: shingle_recall 下降 -0.0536
- ⚠️ parse/pdf/en_arxiv_attention.pdf: shingle_recall 下降 -0.0060
- ⚠️ parse/pdf/en_paper_tracemonkey.pdf: median_s 慢了 +1.255s
- ⚠️ budget/pdf/zh_wiki_python.pdf: coverage 下降 -0.0040
- ⚠️ search/extra/pdf/xt_ruled_table.pdf: occurrence_ratio 下降 -1.0000
- ⚠️ search/pdf/en_arxiv_attention.pdf: occurrence_ratio 下降 -0.0710
- ⚠️ cache/pdf/scanned_zh.pdf: cold_s 慢了 +0.377s
- ⚠️ av/extra/audio/xt_zh_mp3.mp3: seconds 慢了 +0.467s

## 改进清单

- ✅ parse/extra/audio/xt_zh_mp3.mp3: median_s 快了 -4.596s
- ✅ parse/extra/dirs/mixed: median_s 快了 -1.334s
- ✅ parse/extra/images/xt_ocr_dense_zh.png: median_s 快了 -1.964s
- ✅ parse/extra/images/xt_ocr_rotated.png: median_s 快了 -1.341s
- ✅ parse/extra/images/xt_ocr_simple.png: median_s 快了 -0.360s
- ✅ parse/extra/pdf/xt_blank.pdf: median_s 快了 -2.960s
- ✅ parse/extra/pdf/xt_mixed_scan.pdf: median_s 快了 -0.227s
- ✅ parse/extra/pdf/xt_ruled_table.pdf: token_precision 上升 +0.3681
- ✅ parse/extra/pdf/xt_truncated.pdf: median_s 快了 -6.373s
- ✅ parse/extra/video/xt_speech.mp4: median_s 快了 -0.561s
- ✅ parse/extra/xlsx/xt_large.xlsx: median_s 快了 -1.056s
- ✅ parse/images/en_easyocr_english.png: median_s 快了 -0.260s
- ✅ parse/pdf/en_arxiv_attention.pdf: token_precision 上升 +0.0448
- ✅ parse/pdf/scanned_en.pdf: median_s 快了 -0.369s
- ✅ parse/pdf/scanned_zh.pdf: median_s 快了 -0.270s
- ✅ parse/pdf/zh_wiki_python.pdf: token_precision 上升 +0.0141
- ✅ parse/video/big_buck_bunny.mp4: median_s 快了 -0.349s
- ✅ cli/audio/en_jfk.flac: cli_s 快了 -27.282s
- ✅ cli/audio/zh_funasr_example.wav: cli_s 快了 -35.371s
- ✅ cli/extra/audio/xt_en_noisy.wav: cli_s 快了 -13.875s
- ✅ cli/extra/audio/xt_long_zh.wav: cli_s 快了 -32.343s
- ✅ cli/extra/audio/xt_silence.wav: cli_s 快了 -4.926s
- ✅ cli/extra/audio/xt_zh_mp3.mp3: cli_s 快了 -21.167s
- ✅ cli/extra/csv/xt_bom.csv: cli_s 快了 -0.182s
- ✅ cli/extra/csv/xt_comma.csv: cli_s 快了 -0.231s
- ✅ cli/extra/csv/xt_gbk.csv: cli_s 快了 -0.154s
- ✅ cli/extra/csv/xt_semicolon.csv: cli_s 快了 -0.207s
- ✅ cli/extra/csv/xt_tab.tsv: cli_s 快了 -0.262s
- ✅ cli/extra/dirs/mixed: cli_s 快了 -0.319s
- ✅ cli/extra/docx/xt_rich.docx: cli_s 快了 -0.388s
- ✅ cli/extra/edge/unsupported.xyz: cli_s 快了 -0.240s
- ✅ cli/extra/epub/xt_book.epub: cli_s 快了 -0.233s
- ✅ cli/extra/html/xt_noisy.html: cli_s 快了 -0.403s
- ✅ cli/extra/images/xt_ocr_dense_zh.png: cli_s 快了 -5.470s
- ✅ cli/extra/images/xt_ocr_rotated.png: cli_s 快了 -3.682s
- ✅ cli/extra/images/xt_ocr_simple.png: cli_s 快了 -4.728s
- ✅ cli/extra/md/xt_doc.md: cli_s 快了 -0.278s
- ✅ cli/extra/pdf/xt_blank.pdf: cli_s 快了 -3.801s
- ✅ cli/extra/pdf/xt_borderless_table.pdf: cli_s 快了 -0.304s
- ✅ cli/extra/pdf/xt_large.pdf: cli_s 快了 -0.292s
- ✅ cli/extra/pdf/xt_mixed_scan.pdf: cli_s 快了 -6.988s
- ✅ cli/extra/pdf/xt_rotated.pdf: cli_s 快了 -0.292s
- ✅ cli/extra/pdf/xt_ruled_table.pdf: cli_s 快了 -0.389s
- ✅ cli/extra/pdf/xt_truncated.pdf: cli_s 快了 -7.005s
- ✅ cli/extra/pptx/xt_deck.pptx: cli_s 快了 -0.593s
- ✅ cli/extra/text/xt_code.py: cli_s 快了 -0.374s
- ✅ cli/extra/text/xt_log.txt: cli_s 快了 -0.211s
- ✅ cli/extra/video/xt_short.mp4: cli_s 快了 -0.952s
- ✅ cli/extra/video/xt_speech.mp4: cli_s 快了 -34.172s
- ✅ cli/extra/xlsx/xt_formula_cached.xlsx: cli_s 快了 -0.949s
- ✅ cli/extra/xlsx/xt_formula_raw.xlsx: cli_s 快了 -0.908s
- ✅ cli/extra/xlsx/xt_large.xlsx: cli_s 快了 -3.398s
- ✅ cli/extra/xlsx/xt_workbook.xlsx: cli_s 快了 -0.783s
- ✅ cli/html/en_wikipedia.html: cli_s 快了 -0.295s
- ✅ cli/html/zh_wikipedia.html: cli_s 快了 -0.666s
- ✅ cli/images/en_easyocr_english.png: cli_s 快了 -4.782s
- ✅ cli/images/en_tessdoc_eurotext.png: cli_s 快了 -4.373s
- ✅ cli/images/zh_easyocr_chinese.jpg: cli_s 快了 -5.170s
- ✅ cli/pdf/en_arxiv_attention.pdf: cli_s 快了 -1.155s
- ✅ cli/pdf/en_dummy.pdf: cli_s 快了 -0.218s
- ✅ cli/pdf/en_paper_tracemonkey.pdf: cli_s 快了 -1.908s
- ✅ cli/pdf/scanned_en.pdf: cli_s 快了 -5.351s
- ✅ cli/pdf/scanned_zh.pdf: cli_s 快了 -5.148s
- ✅ cli/pdf/zh_wiki_microsoft.pdf: cli_s 快了 -1.920s
- ✅ cli/pdf/zh_wiki_python.pdf: cli_s 快了 -2.514s
- ✅ cli/pptx/poi_SampleShow.pptx: cli_s 快了 -0.303s
- ✅ cli/pptx/pythonpptx_test.pptx: cli_s 快了 -0.544s
- ✅ cli/video/big_buck_bunny.mp4: cli_s 快了 -6.484s
- ✅ cli/xlsx/microsoft_sample.xlsx: cli_s 快了 -0.835s
- ✅ pdf_options/extra/pdf/xt_blank.pdf: median_s 快了 -4.118s
- ✅ pdf_options/extra/pdf/xt_mixed_scan.pdf: median_s 快了 -2.914s
- ✅ pdf_options/extra/pdf/xt_truncated.pdf: median_s 快了 -7.889s
- ✅ pdf_options/pdf/en_paper_tracemonkey.pdf: median_s 快了 -0.243s
- ✅ pdf_options/pdf/scanned_en.pdf: median_s 快了 -0.495s
- ✅ pdf_options/pdf/scanned_zh.pdf: median_s 快了 -0.390s
- ✅ pdf_options/pdf/zh_wiki_microsoft.pdf: median_s 快了 -5.442s
- ✅ render/extra/pdf/xt_blank.pdf: md_s 快了 -3.679s
- ✅ render/extra/pdf/xt_blank.pdf: json_s 快了 -3.609s
- ✅ render/extra/pdf/xt_blank.pdf: text_s 快了 -3.885s
- ✅ render/extra/pdf/xt_large.pdf: md_s 快了 -0.154s
- ✅ render/extra/pdf/xt_large.pdf: json_s 快了 -0.190s
- ✅ render/extra/pdf/xt_large.pdf: text_s 快了 -0.202s
- ✅ render/extra/pdf/xt_mixed_scan.pdf: md_s 快了 -2.020s
- ✅ render/extra/pdf/xt_mixed_scan.pdf: json_s 快了 -1.506s
- ✅ render/extra/pdf/xt_mixed_scan.pdf: text_s 快了 -0.993s
- ✅ render/extra/pdf/xt_truncated.pdf: md_s 快了 -12.992s
- ✅ render/extra/pdf/xt_truncated.pdf: json_s 快了 -19.700s
- ✅ render/extra/pdf/xt_truncated.pdf: text_s 快了 -22.365s
- ✅ render/extra/xlsx/xt_large.xlsx: md_s 快了 -4.061s
- ✅ render/extra/xlsx/xt_large.xlsx: json_s 快了 -2.506s
- ✅ render/extra/xlsx/xt_large.xlsx: text_s 快了 -5.123s
- ✅ render/pdf/scanned_en.pdf: md_s 快了 -1.553s
- ✅ render/pdf/scanned_en.pdf: json_s 快了 -0.938s
- ✅ render/pdf/scanned_en.pdf: text_s 快了 -1.242s
- ✅ render/pdf/scanned_zh.pdf: md_s 快了 -0.702s
- ✅ render/pdf/scanned_zh.pdf: json_s 快了 -1.104s
- ✅ render/pdf/scanned_zh.pdf: text_s 快了 -0.784s
- ✅ budget/extra/pdf/xt_blank.pdf: seconds 快了 -4.096s
- ✅ budget/extra/pdf/xt_large.pdf: seconds 快了 -1.517s
- ✅ budget/extra/pdf/xt_mixed_scan.pdf: seconds 快了 -2.798s
- ✅ budget/extra/pdf/xt_truncated.pdf: seconds 快了 -7.995s
- ✅ budget/extra/xlsx/xt_large.xlsx: seconds 快了 -64.738s
- ✅ budget/pdf/en_paper_tracemonkey.pdf: seconds 快了 -5.046s
- ✅ budget/pdf/scanned_en.pdf: seconds 快了 -2.939s
- ✅ budget/pdf/scanned_zh.pdf: seconds 快了 -1.844s
- ✅ budget/pdf/zh_wiki_microsoft.pdf: seconds 快了 -0.381s
- ✅ budget/pdf/zh_wiki_python.pdf: seconds 快了 -8.860s
- ✅ budget/xlsx/microsoft_sample.xlsx: seconds 快了 -0.784s
- ✅ search/pdf/en_arxiv_attention.pdf: seconds 快了 -0.883s
- ✅ search/pdf/zh_wiki_microsoft.pdf: seconds 快了 -1.919s
- ✅ cache/extra/pdf/xt_blank.pdf: cold_s 快了 -3.289s
- ✅ cache/extra/pdf/xt_mixed_scan.pdf: cold_s 快了 -0.242s
- ✅ cache/extra/pdf/xt_truncated.pdf: cold_s 快了 -6.935s
- ✅ cache/extra/xlsx/xt_large.xlsx: cold_s 快了 -1.850s
- ✅ cache/pdf/en_paper_tracemonkey.pdf: cold_s 快了 -0.207s
- ✅ cache/pdf/zh_wiki_microsoft.pdf: cold_s 快了 -2.683s
- ✅ cache/pdf/zh_wiki_python.pdf: cold_s 快了 -3.942s
- ✅ collection/extra/dirs/mixed: parallel_s 快了 -2.146s
- ✅ av/extra/audio/xt_en_noisy.wav: seconds 快了 -0.868s
- ✅ av/extra/audio/xt_long_zh.wav: seconds 快了 -0.193s
- ✅ av/extra/audio/xt_silence.wav: seconds 快了 -0.332s
- ✅ av/extra/images/xt_ocr_simple.png: seconds 快了 -0.152s
- ✅ av/pdf/scanned_zh.pdf: seconds 快了 -0.882s

