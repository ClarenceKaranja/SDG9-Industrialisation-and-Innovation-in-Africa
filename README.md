# SDG 9: Is Africa building its economy on factories?

An interactive dashboard on manufacturing, internet use and research spending, with a focus on Africa. Part of a series with one project for each Sustainable Development Goal.

**Finding.** Not so far. Manufacturing made up 9.4% of Sub-Saharan Africa's economy in 2025, down from 13.7% in 2000. Between 2005 and 2025, people online rose from 2 to 38 of every 100.

![Two charts. Left: manufacturing as a share of the economy since 2000, falling in Sub-Saharan Africa and Kenya. Right: people online since 2000, rising in all three places shown.](results/factories_and_internet.png)

## Open the dashboard

Download the project and open `dashboard/index.html` in a browser. It needs no server and no internet connection. You can:

- guess how much of Kenya's economy is manufacturing, then check
- compare two places on factories and internet use
- see where manufacturing grew or shrank
- see what African countries spend on research

## Problem

SDG 9 asks for more industry, especially in the poorest countries, and for wider internet access and more research. This project looks at whether all three are moving in Africa.

## Key findings

- Manufacturing fell from 13.7% of Sub-Saharan Africa's economy in 2000 to 9.4% in 2025. The world share was 15.1% in 2025.
- The share fell in 115 of 155 countries between 2000 and 2024, including 22 of 33 in Sub-Saharan Africa.
- In Kenya, manufacturing fell from 10% of the economy in 2000 to 7% in 2025.
- People online in Sub-Saharan Africa rose from 2 of every 100 in 2005 to 38 in 2025.
- Kenya had the highest research spending among 26 African countries with a figure since 2015, at 0.84% of the economy.

## Data and ethics

| Series | Code | Original source |
|---|---|---|
| Manufacturing, value added, % of GDP | `NV.IND.MANF.ZS` | World Bank national accounts |
| People using the internet, % of population | `IT.NET.USER.ZS` | International Telecommunication Union |
| Research and development spending, % of GDP | `GB.XPD.RSDV.GD.ZS` | UNESCO Institute for Statistics |

Licence: CC BY 4.0, as stated in the World Bank's record for each series. Download date, web address and checksum for each file are in [`data/sources.json`](data/sources.json).

The data are national and regional figures, with no personal information. Limits to keep in mind:

- A smaller share does not mean factories make less. Other parts of the economy, such as services, may simply have grown faster.
- Countries sometimes change how they measure their economy, and the share can jump from one year to the next as a result.
- Small workshops and informal businesses are hard to count and may be missing.
- Research figures are for different years, and many countries have none. The regional totals in the source file are faulty, so this page does not use them.
- More people online does not show that the internet replaced factories. There is no forecast here.

## Methods

1. **Change in manufacturing.** Each country's share in 2024 compared with 2000, for the 155 countries with both figures.
2. **Research spending.** Each country's latest figure since 2015. Regional totals are left out because the source file holds impossible values for them.
3. **No forecast.** Shares move with prices, with other sectors and with changes in method, which a trend cannot see.

## Reproduce it

Python 3.13.

```
pip install -r requirements.txt
python src/build.py
python src/check.py
```

`build.py` rebuilds every table and the dashboard data from the files in `data/raw`. `check.py` recalculates the published figures with separate code and confirms they match. To refresh the data, run `python src/download_data.py` first; newer files will change the results. [`notebooks/main.ipynb`](notebooks/main.ipynb) walks through the analysis.

## Future improvements

- Add the value of goods made, as well as the share.
- Add jobs in manufacturing.

Author: Clarence Karanja
