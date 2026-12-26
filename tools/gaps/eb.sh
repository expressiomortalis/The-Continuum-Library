# eb.sh : lines of regexes on stdin -> matching EBSCO Research Starters pages (list in ebsco_urls.txt, from their sitemap)
while read -r w; do echo "$w => $(grep -iE "$w" /home/claude/data/r2/gaps/ebsco_urls.txt | cut -d/ -f5- | awk '{print length, $0}' | sort -n | cut -d' ' -f2 | head -${1:-7} | tr '\n' ' ')"; done
