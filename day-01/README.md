# Day 1: Get the data

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day1.png)

> How: open Day 1 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day1.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Power BI: Home > Get data > Text/CSV
- Excel: Data > From Text/CSV; Sheets: File > Import
- Your chain is your practice shop, its city (set your set number (it is in your classroom))

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-powerbi-analyst` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-powerbi-analyst.git` (first time only), then `%cd cbc-internship-powerbi-analyst` and `!git pull`; in Colab put `!` before every command below.
2. Not done Day 0 yet? Do it first (open Day 0 above): your repo `cbc-internship-powerbi-analyst` must be on GitHub before you start.
3. Make the folder: `mkdir -p day-01` (it is fine if it is already there).
4. Make the file `day-01/get_data.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-01/get_data.py`. Colab: start a new cell with the line `%%writefile day-01/get_data.py`, paste the script under it and run the cell.
5. Run it from the repo folder: `python day-01/get_data.py`. Colab: `!python day-01/get_data.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day1.png`.
7. When you run it, it writes data/sales_raw.csv.
8. Load data/sales_raw.csv into Power BI Desktop, Excel or Google Sheets. The row count must match.
9. Finish `day-01/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day1.png` and add the line `![output](output_day1.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 1: Get the data"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-powerbi-analyst/tree/main/day-01 and check your files are there. Copy that address, paste it in the Day 1 box below and press Send. Day 2 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-powerbi-analyst` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Load the your practice shop sales file and match its row count.

## Run
```
python day-01/get_data.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
