# Website page test cases

Run the app with `npm run frontend:dev` from the project root. Then run
`npm --workspace frontend run test:pages` and `npm run frontend:build`.
The page suite uses a disposable headless browser profile. It mocks identity
and read responses for private pages, so it does not create users, send chat
messages, upload files, or change database settings.

## Route inventory and automated smoke result

| ID | Route | Page | Access | Automated check | Result |
| --- | --- | --- | --- | --- | --- |
| P01 | `/` | Landing or chat redirect | Public | Guest landing content renders | Pass |
| P02 | `/login` | Login | Public | Form page renders | Pass |
| P03 | `/register` | Register | Public | Form page renders | Pass |
| P04 | `/oauth-callback` | OAuth callback | Public | Error outcome renders for denied access | Pass |
| P05 | `/chat` | Chat | Signed in | Guest goes to login; mocked user sees chat | Pass |
| P06 | `/settings` | Settings | Signed in | Guest goes home; mocked user sees settings | Pass |
| P07 | `/help` | Help | Signed in | Guest goes home; mocked user sees help | Pass |
| P08 | `/contact` | Contact | Signed in | Guest goes home; mocked user sees contact | Pass |
| P09 | `/scanner` | Question Scanner | Signed in | Guest goes home; mocked user sees scanner | Pass |
| P10 | Any unknown path | Not Found | Public | Error page renders | Pass |

The automated check also fails when a page throws an uncaught JavaScript error.
It verifies the frontend to backend health route before opening pages. It also
checks login and provider controls, the chat composer, Settings tab switching,
empty Contact form validation, scanner file selection, and the Not Found Home
control.

## Functional regression cases

These cases need controlled test credentials and fixtures. Record Pass, Fail,
or Blocked for each case before a release. Use a dedicated test account and
test data; do not run destructive actions against production data.

| Case | Page | Steps | Expected result |
| --- | --- | --- | --- |
| L01 | Landing | Open `/` as a guest; use Login and Register links | Each link opens its intended route; no blank screen |
| L02 | Landing | Use section links, FAQ, and mobile navigation | Links and sections are reachable at desktop and phone widths |
| A01 | Login | Submit empty or invalid credentials | Required field or authentication error appears; no login occurs |
| A02 | Login | Toggle password visibility | The password field changes between masked and visible |
| A03 | Login | Log in with a test account; refresh `/chat` | User remains signed in and chat is available |
| A04 | Login | Open reset password, username lookup, and verify email flows | Each dialog opens, validates input, and shows a useful response |
| R01 | Register | Open the page and inspect both provider actions | Google and GitHub sign-up actions are visible and enabled |
| R02 | Register | Open Terms and Privacy dialogs | Each dialog is readable and can be closed |
| R03 | Register | Complete Google and GitHub sign-up with separate test accounts | Account creation finishes once and the user reaches the intended page |
| O01 | OAuth callback | Open with `?error=access_denied` or no token | Friendly error and a recovery route are shown |
| O02 | OAuth callback | Complete a provider login with a test account | Valid token is accepted and the user is redirected |
| C01 | Chat | Open `/chat` as a guest | Redirects to `/login` |
| C02 | Chat | Send a safe test prompt | One response appears; message is saved to history |
| C03 | Chat | Send a prompt injection fixture | Security result is shown without silently following the injected instruction |
| C04 | Chat | Open history, search, start a new chat, and reload | Expected messages persist and navigation does not lose the active session |
| C05 | Chat | Stop and restart the backend while chat is open | Offline status appears, then clears after the health check recovers |
| C06 | Chat | Test image/PDF attachment and cancel/remove controls | Supported files attach and can be removed without sending |
| S01 | Settings | Open every tab | Profile, security, appearance, and general content renders |
| S02 | Settings | Edit profile, save, then reload | Saved values persist and success/error feedback is accurate |
| S03 | Settings | Change theme and security preferences, then reload | Values persist and the visible state matches the saved state |
| S04 | Settings | Sign out | Protected routes become inaccessible |
| H01 | Help | Search for an article and open it | Matching result opens; clearing search restores the list |
| H02 | Help | Open report issue and contact paths | Dialog and navigation work; invalid submissions are rejected |
| T01 | Contact | Submit empty or malformed contact form | Name, email, subject, and message errors are shown |
| T02 | Contact | Submit valid test contact and newsletter requests | One confirmation or actionable error appears for each request |
| Q01 | Question Scanner | Select PDF, JPG, PNG, and WEBP fixtures | Supported files are accepted and selected filename is visible |
| Q02 | Question Scanner | Select unsupported or over 25 MB fixture | Clear validation error appears; no upload starts |
| Q03 | Question Scanner | Scan a known question paper fixture | Extracted questions, parts, options, and marks match the fixture |
| Q04 | Question Scanner | Generate answers with a test API key, then remove it | Answers appear or an actionable error appears; key is not displayed in logs |
| N01 | Not Found | Open an unknown route; click Home and Go Back | Error page renders and both controls navigate as labeled |
| X01 | All pages | Repeat at desktop and phone widths; use keyboard Tab/Enter | No clipped primary controls; visible focus and usable navigation |

## Current findings

- All ten route outcomes pass the automated browser smoke checks, including
  guest redirects and authenticated page rendering with mocked identity.
- No uncaught page JavaScript errors occurred in that run.
- Real login, registration, chat, contact submission, scanner processing,
  profile saves, and third-party OAuth remain manual release cases because
  they need dedicated test credentials and fixtures.
