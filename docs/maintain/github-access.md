# GitHub Access

The exhibit's code, this manual, its password list and its station kit
are kept on **GitHub**, a website that stores files and every change made
to them. They belong to one GitHub **organization**, **orbital-reach**:
<https://github.com/orbital-reach>. This page says who can open each one,
how to let a new person in, how to use the codes GitHub asks for from a
phone, and how to hand the whole organization on to whoever looks after
the exhibit next.

!!! danger "The password list opens the whole exhibit, and this organization"
    Whoever is given the passwords repository can read every password,
    and download the station kit. With the kit's passphrase from the list,
    they can switch the exhibit's smart plugs and log in to its arm. The
    list also holds the
    [organization's own account](#organization-account), an owner: with
    it, they can change or delete anything here. Give the list only to
    people who look after the exhibit.

!!! warning "Not yet tried"
    Nobody has yet followed these steps on the orbital-reach organization.
    The button names are from GitHub's, Duo's and Google's own help pages,
    linked below. If a screen differs from this page, follow that
    company's help pages; if they do not help, see
    [Getting Help](../fix/index.md#when-to-call-for-help).

## Who Can Open What

The organization holds three **repositories**, each a folder of files
with its own page on GitHub:

| What | Where | Who can open it |
|---|---|---|
| The code | <https://github.com/orbital-reach/code> | anyone, with no account |
| This manual's files | <https://github.com/orbital-reach/manual> | anyone, with no account |
| The password list | <https://github.com/orbital-reach/passwords> | the organization's **owners**, and the people given the passwords repository |
| The station kit | the passwords repository's **Releases**: <https://github.com/orbital-reach/passwords/releases> | the same people as the password list |

Anyone can **suggest** a change to the code or this manual, for an owner
to accept ([Sharing a Fix](../fix/index.md#sharing-a-fix)). Changing them
directly takes the steps below.

## A GitHub Account for Each Person

Everyone given access needs a free GitHub account of their own:
<https://github.com/signup>. Never share one account between people:
access is given, and taken away, one account at a time. Ask them for
their **username**. The one exception is the
[organization's own account](#organization-account), kept for when no
owner can sign in.

GitHub may ask an account to turn on
[two-factor authentication](#two-factor), below.

## Signing In and Opening the Organization { #signing-in }

1. Open <https://github.com/login>.
2. Type your username or email address and your password, and press
   **Sign in**.
3. If GitHub asks for a code from your phone, see
   [Signing In with a Code](#code-sign-in), below. If it says it has
   sent a code to your email instead, open that email and type the code.
4. Open <https://github.com/orbital-reach>. Its list of repositories shows
   the ones you can open. The password list, **passwords**, is there only
   for owners and for the people given it
   ([Giving Someone the Password List and Kit](#password-list)).

Someone given access for the first time accepts the invitation GitHub
emails them first, signed in.

## Two-Factor Codes on a Phone { #two-factor }

**Two-factor authentication** means that signing in takes a code from a
phone as well as the password. GitHub requires it of many accounts,
owners of an organization with repositories among them, and gives 45 days
to turn it on once it asks. The steps here use **Duo Mobile**, a phone
app that shows the codes. Any app that makes six-digit sign-in codes
works the same way.

### Installing Duo Mobile

On the phone, open the **App Store** (iPhone) or **Google Play**
(Android), search for **Duo Mobile**, and install the one from **Duo
Security LLC**. It needs no account of its own.

### Turning On Two-Factor for Your Account

On a computer, signed in to GitHub with your own account:

1. Press your picture at the top right of any GitHub page, then
   **Settings**.
2. On the left, under **Access**, press **Password and authentication**.
3. Under **Two-factor authentication**, press **Enable two-factor
   authentication**. A square black-and-white pattern, a **QR code**,
   appears.
4. On the phone, open Duo Mobile, tap **Add**, then **Use QR code**, and
   point the phone's camera at the QR code. If it asks for a name, type
   **GitHub** and your username, and tap **Save**.
5. In Duo Mobile, tap the new account's row: it shows a code that lasts
   30 seconds. Type it into GitHub's box under **Verify the code from the
   app**.
6. Under **Save your recovery codes**, press **Download**. The file holds
   16 **recovery codes**: each one signs in once, without the phone.
   Print it, or keep it anywhere but on the phone.
7. Press **I have saved my recovery codes**.

GitHub's own steps:
[Configuring two-factor authentication](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication).
Duo's:
[Third-Party Accounts](https://guide.duo.com/third-party-accounts).

### Signing In with a Code { #code-sign-in }

After the password, GitHub asks for a code. Open Duo Mobile, tap the
GitHub account's row, and type the code it shows. Without the phone:
under **More options**, press **2FA recovery code**, type one recovery
code, and press **Verify**. Each recovery code works only once.

### Moving the Codes to Another Phone { #new-phone }

For a new phone, or to give the codes to someone else. Signed in to
GitHub on a computer:

1. Open **Settings**, then **Password and authentication**, as above.
2. Under **Two-factor methods**, beside **Authenticator app**, press
   **Edit**. If it shows a button of three dots instead, press it, then
   **Edit**.
3. On the new phone, add the QR code to Duo Mobile, as in step 4 above,
   and type its code under **Verify the code from the app**.
4. Press **Save**. The recovery codes stay the same.
5. Only then delete the GitHub account from Duo Mobile on the old phone.

GitHub's own steps:
[Changing your two-factor authentication method](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/changing-two-factor-authentication-delivery-methods-for-your-mobile-device).

## Giving Someone the Password List and Kit { #password-list }

An owner of the organization does this, signed in to GitHub:

1. Open <https://github.com/orbital-reach/passwords>.
2. Press **Settings**, under the repository's name, then
   **Collaborators & teams** on the left.
3. Press **Add people**, type their username, and press their name in the
   list that appears.
4. Under **Choose a role**, choose **Write**, so they can change the list
   and add a new station kit. Then press **Add** *their name* **to
   passwords**.
5. GitHub sends them an invitation by email. They open it and accept it:
   until they do, the list will not open for them.
6. Ask them to open the list, signed in, to check.

**Keep at least two people on it**, so that one lost account does not lose
the list. Owners can always open it, without these steps.

The organization's **Settings**, **Member privileges**, **Base
permissions** should say **No permission**. Otherwise every member of the
organization may be able to open the list, given it or not.

## Handing On the Organization { #handing-on }

When someone new takes over the exhibit, make them an **owner**. Owners
can do everything on this page, and open every repository.

1. Signed in as an owner, open <https://github.com/orbital-reach>, and
   press **People**.
2. Press **Invite member**, type their username, and press **Invite**.
3. Under **Role in the organization**, choose **Owner**, then press
   **Send invitation**.
4. They accept the invitation from their email **within seven days**:
   after that it expires, and has to be sent again.
5. Ask them to open the password list, signed in, to check.
6. If the person handing over is the one whose phone gets the
   organization's own account's codes, move them to the new owner's
   phone: [Moving Its Codes to Your Phone](#organization-codes).

**Keep at least two owners**, so that one lost account does not lock
everyone out. Only then should the person handing over leave. The
repositories stay where they are, and their addresses do not change.
GitHub's own steps:
[Inviting users to join your organization](https://docs.github.com/en/organizations/managing-membership-in-your-organization/inviting-users-to-join-your-organization)
and
[Maintaining ownership continuity for your organization](https://docs.github.com/en/organizations/managing-peoples-access-to-your-organization-with-roles/maintaining-ownership-continuity-for-your-organization).

## The Organization's Own Account { #organization-account }

Besides each person's own account, the organization has an account of its
own: a GitHub account made with the exhibit's own Gmail address, and an
owner of the organization. It is a spare key, for when no owner can sign
in with their own account: sign in with it, and make a new owner
([Handing On the Organization](#handing-on)). Its username, password and
recovery codes, its Gmail address and password, and whose phones get its
codes are in the password list, under **GitHub and Email**.

### Signing In as the Organization

1. Sign out of your own GitHub account first (your picture at the top
   right, then **Sign out**), or use a private window.
2. Sign in at <https://github.com/login> with its username and password
   from the list.
3. For the code, ask the person the list names under **GitHub's
   two-factor codes go to** for the code their Duo Mobile shows. Without
   them, use one of the list's recovery codes (**More options**, **2FA
   recovery code**), then delete that code from the list the same day: it
   works only once.

When few recovery codes are left: **Settings**, **Password and
authentication**, **View** beside **Recovery codes**, then **Generate new
recovery codes**. Put the new ones in the list in place of the old ones,
which stop working.

### Moving Its Codes to Your Phone { #organization-codes }

Do this when the person whose phone gets its codes is leaving the
exhibit, while they can still give you a code. Sign in as the
organization (above), then follow
[Moving the Codes to Another Phone](#new-phone), with your phone as the
new one. Then change the list's **GitHub's two-factor codes go to** line
to your name.

### Its Gmail Account { #organization-gmail }

GitHub sends this account's password resets to its Gmail address, so the
Gmail account matters as much. Google may also ask for a phone, on a new
computer. When the person whose phone the list names is leaving:

1. Sign in at <https://myaccount.google.com> with the Gmail address and
   password from the list.
2. Press **Security & sign-in**. Under **How you sign in to Google**,
   press **Recovery phone**, then **Edit** beside the number, and give
   your own.
3. If **2-Step Verification** is on there too, open
   <https://myaccount.google.com/two-step-verification/authenticator>,
   press **Set up authenticator**, and follow the steps on the screen.
   Where it shows a QR code, add it to Duo Mobile as for GitHub.
4. Change the list's **The email's recovery phone belongs to** line to
   your name.

Google's own steps:
[Recovery phone](https://support.google.com/accounts/answer/183723) and
[2-Step Verification](https://support.google.com/accounts/answer/185839).

## Letting Someone Change the Code or Manual { #code-and-manual }

The same steps as
[Giving Someone the Password List and Kit](#password-list), in the code's
repository, <https://github.com/orbital-reach/code>, or this manual's,
<https://github.com/orbital-reach/manual>, choosing **Write**. How to
change this manual is in its
[HOW-TO-EDIT](https://github.com/orbital-reach/manual/blob/main/HOW-TO-EDIT.md).

## Taking Access Away

1. Open the repository, and press **Settings**, then
   **Collaborators & teams**.
2. Press **Remove** beside their name.

An owner is taken off on the organization's page instead: **People**,
tick their name, then **Remove from organization** and **Remove members**.
Taking someone off does not take back what they have already read or
downloaded. If they could open the password list, change the
organization's own account's password (**Settings**, **Password and
authentication**) and its Gmail's (Google's **Security & sign-in**
page), and put the new ones in the list.
