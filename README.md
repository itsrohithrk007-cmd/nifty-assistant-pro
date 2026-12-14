# Nifty Assistant (Nifty 50 / 200 / 500) - setup and update guide

Not licensed investment advice. Scores are rule-based, not guaranteed. Prices on the page are end-of-day plus delayed quotes (about 5-15 minutes behind), never per-second.

## A. First-time setup (about 10 minutes)
1. Create a new GitHub repository (Public, so the free page works).
2. Upload these files to the repo root: `scanner.py`, `quotes.py`, `template.html`, `tickers.txt`, `requirements.txt`, `README.md`.
3. Workflows must live in `.github/workflows/`. Click Add file > Create new file, type `.github/workflows/daily.yml` as the name (typing the slashes makes folders), paste the contents of `daily.yml`, commit. Do the same for `.github/workflows/quotes.yml`.
4. Repo Settings > Actions > General > Workflow permissions > "Read and write permissions" > Save.
5. Actions tab > "Update Nifty Assistant" > Run workflow. Wait for the green tick (Nifty 500 can take 10-30 minutes).
6. Only after that finished: Settings > Pages > Source "Deploy from a branch", branch `main`, folder `/docs`, Save. Your link: https://YOUR-NAME.github.io/REPO-NAME/

## B. If you already have the old version running
Upload and replace `scanner.py` and `template.html`, add `quotes.py`, add `.github/workflows/quotes.yml` (step 3 above), optionally replace `daily.yml`. Then run "Update Nifty Assistant" once.

## C. What is new
- Dropdown: Nifty 50 / 200 / 500, plus a search box. The index lists are downloaded from NSE each day. If a list cannot be downloaded the option is greyed out and a note explains why.
- Delayed live price beside each Entry price (refreshes about every minute in the browser; the data file updates about every 5 minutes on weekdays 9:10 AM to 3:45 PM IST). Shown with a timestamp. Outside market hours it shows closing prices.
- My holdings: saved in your browser, and/or in `docs/holdings.json` on GitHub (works on every device). Format:
  `[{"symbol":"HCLTECH","price":1536,"qty":10,"date":"2026-12-14","type":"short"}]`
  type is "short" or "long". The repo is public, so anyone can read that file.
- Small budget tab: type an amount (for example 100, 250, 5000) to see affordable stocks with analysis, share count and maximum loss at the stop. Read the fees warning there: tiny trades lose a large share to fixed charges.

## D. Honest limits
- The Nifty 200/500 list download and the 5-minute quote job could not be tested against the real NSE/Yahoo sites while building. If something fails, open the Actions tab, click the red run and send the error text.
- Yahoo may rate-limit a 500-stock scan; the scanner retries and reports how many stocks it covered.
- Headlines are fetched for Nifty 50, your GitHub holdings and the top-40 scoring stocks only.
- The quote job makes a commit every 5 minutes during market hours, so the commit history gets long. GitHub may delay scheduled runs and pauses them after about 60 days without repo activity.
- Verify the Nifty 50 list in `tickers.txt` against niftyindices.com occasionally.
