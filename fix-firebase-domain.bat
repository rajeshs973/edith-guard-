@echo off
echo ========================================
echo Firebase Authorized Domain Fix Script
echo ========================================
echo.
echo This will open Firebase Console in your browser.
echo You MUST add 'localhost' manually - there's no CLI command for this.
echo.
echo Opening Firebase Console in 3 seconds...
timeout /t 3 /nobreak >nul
start https://console.firebase.google.com/project/edtech-guard/authentication/settings
echo.
echo ========================================
echo INSTRUCTIONS:
echo ========================================
echo.
echo 1. Look for "Authorized domains" section (scroll down)
echo 2. Click "Add domain" button
echo 3. Type: localhost
echo 4. Click "Add"
echo 5. Repeat for: 127.0.0.1
echo 6. Click "Save" if prompted
echo.
echo After adding domains:
echo 7. Close this window
echo 8. Restart your dev server: npm run frontend:dev
echo 9. Try signing in again
echo.
echo ========================================
pause
