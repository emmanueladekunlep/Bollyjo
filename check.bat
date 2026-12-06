@echo off
setlocal
set PASS=0
set FAIL=0
echo ================================================
echo  BOLLYJO JOCKY BEE - CHECK - PASS / FAIL
echo  BLUE #0A2A5E - BN 10028437 - DAMOLAPA, IKORODU, LAGOS
echo ================================================
for %%F in (package.json vite.config.js vercel.json index.html .env.example .gitignore README.md src\main.jsx src\App.jsx src\index.css public\logo.png public\sign.png public\front.jpeg public\inside.jpeg public\inside2.jpeg public\bread.jpeg public\eggs.jpeg public\kitchen.jpeg public\cosmetics.jpeg public\perfumes.jpeg public\toiletries.jpeg public\manager.jpeg) do (
  if exist "%%F" (echo PASS %%F & set /a PASS+=1) else (echo FAIL %%F & set /a FAIL+=1)
)
findstr /C:"#0A2A5E" vite.config.js >nul && (echo PASS BLUE vite & set /a PASS+=1) || (echo FAIL BLUE vite & set /a FAIL+=1)
findstr /C:"#0A2A5E" index.html >nul && (echo PASS BLUE index & set /a PASS+=1) || (echo FAIL BLUE index & set /a FAIL+=1)
findstr /C:"#0A2A5E" src\index.css >nul && (echo PASS BLUE css & set /a PASS+=1) || (echo FAIL BLUE css & set /a FAIL+=1)
findstr /C:"10028437" index.html >nul && (echo PASS BN index & set /a PASS+=1) || (echo FAIL BN index & set /a FAIL+=1)
findstr /C:"10028437" src\App.jsx >nul && (echo PASS BN App & set /a PASS+=1) || (echo FAIL BN App & set /a FAIL+=1)
findstr /C:"#00FF00" vite.config.js >nul && (echo FAIL NO GREEN vite & set /a FAIL+=1) || (echo PASS NO GREEN vite & set /a PASS+=1)
findstr /C:"#00FF00" index.html >nul && (echo FAIL NO GREEN index & set /a FAIL+=1) || (echo PASS NO GREEN index & set /a PASS+=1)
findstr /C:"#00FF00" src\index.css >nul && (echo FAIL NO GREEN css & set /a FAIL+=1) || (echo PASS NO GREEN css & set /a PASS+=1)
findstr /C:"github" README.md >nul && (echo FAIL README NO GitHub & set /a FAIL+=1) || (echo PASS README NO GitHub & set /a PASS+=1)
echo ================================================
echo  RESULT: PASS=%PASS%  FAIL=%FAIL%
echo ================================================
if %FAIL%==0 (echo ALL PASS - NEXT: npm run build) else (echo FIX FAILS ABOVE)
endlocal
exit /b 0