# `latexmk -g paper.tex`, run in this folder, builds with XeLaTeX into out_dir/
$pdf_mode = 5;
$xelatex = 'xelatex -interaction=nonstopmode %O %S';
$out_dir = 'out_dir';
