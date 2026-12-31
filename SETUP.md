# Setup (Hinglish)

## Pehle (ek baar, lagbhag 1 ghanta)
1. Instagram ko Business/Creator account banayein aur apne Facebook Page se link karein.
2. developers.facebook.com par ek app banayein (aap khud uske admin honge).
3. Graph API Explorer mein ye permissions lein: pages_show_list, pages_read_engagement,
   pages_manage_posts, instagram_basic, instagram_content_publish.
   (Page Business Manager mein ho to ads_read bhi lag sakta hai.)
4. User token ko long-lived token mein badlein (Access Token Debugger > Extend).
5. Us token se `me/accounts?fields=name,id,access_token,instagram_business_account` call karein.
   access_token = PAGE_ACCESS_TOKEN, id = FB_PAGE_ID, instagram_business_account.id = IG_USER_ID.

## GitHub
1. PRIVATE repo banayein aur ye saari files (.github folder samet) upload karein.
2. Settings > Secrets and variables > Actions mein teeno values daalein. Token kisi file ya chat mein na likhein.

## Roz ka use
- posts.csv mein date (IST), image link aur caption bharein. Image ka link public aur seedha JPG hona chahiye
  (private repo ka link nahi chalega).
- Check karne ke baad hi approved = yes karein. Yahi aapka publish approval hai.
- Status `check` aaye to pehle FB/Insta par dekhein. Post nahi hui ho tabhi cell khali karein.

## Test
`pip install requests` phir `python autopost.py` (dry run, kuch publish nahi hota).
Pehla live test: sirf ek row approved = yes, phir Actions > autopost > Run workflow.

## Dhyan dein
GitHub ka schedule kuch der late chal sakta hai. Ye version sirf single JPG photo post karta hai (Reels/carousel nahi).

## Special day banners
1. Ek alag PUBLIC repo `banners` banayein (sirf images ke liye).
2. `pip install "pillow>=10.1"` phir:
   `python festivals.py --brand "Aapka Business" --base-url https://raw.githubusercontent.com/USERNAME/banners/main/`
3. `banners/` ki JPG files public repo mein upload karein aur posts.csv private repo mein update karein.
4. Banner aur date check karke approved = yes karein.
Note: Eid ki date chand dikhne par badal sakti hai.

## Trend agent (special day se 2 din pehle chalta hai)
1. Full auto ke liye repo PUBLIC rakhein (banner link isi se banta hai; captions sabko dikhenge, secrets nahi).
2. Secret: ANTHROPIC_API_KEY (API ka alag paid usage). Variables: BRAND, BUSINESS.
3. Default: post approved = no banti hai; aap dekh kar yes karein.
   Bina dekhe auto publish chahiye to variable AUTO_APPROVE = yes (risk aapka).
4. Test: python trend_agent.py 2027-01-26
