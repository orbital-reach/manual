# GitHub Access

The exhibit's code, this manual, its password list and its station kit
are kept on **GitHub**, a website that stores files and every change made
to them. They belong to one GitHub **organization**, **orbital-reach**:
<https://github.com/orbital-reach>. This page says who can open each one,
how to sign in with the exhibit's own account, how to use the codes
GitHub asks for from a phone, how to let more people in, and how to hand
the whole organization on to whoever looks after the exhibit next.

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
| The password list | <https://github.com/orbital-reach/passwords> | the organization's **owners**, its own account among them, and the people given the passwords repository |
| The station kit | the passwords repository's **Releases**: <https://github.com/orbital-reach/passwords/releases> | the same people as the password list |

Anyone can **suggest** a change to the code or this manual, for an owner
to accept ([Sharing a Fix](../fix/index.md#sharing-a-fix)). Changing them
directly takes the steps below.

## The Organization's Own Account { #organization-account }

The exhibit has its own Gmail address, and its own GitHub account made
with it. That account is an **owner** of the organization: signed in with
it, you can open everything here and do everything on this page.
**Whoever looks after the exhibit can use it, and needs no GitHub account
of their own.**

**Getting its sign-in:** its username, password and recovery codes, and
its Gmail address and password, are in the password list, under **GitHub
and Email**. If you cannot open the list, email
[davis420ben@gmail.com](mailto:davis420ben@gmail.com) to ask for access
to the Orbital Reach email and GitHub account. Anyone who can open the
list can also give them to you.

**When you take it over**, move its codes and its Gmail's recovery phone
to your own phone at once, so signing in no longer needs someone else's:
[Moving Its Codes to Your Phone](#organization-codes) and
[Its Gmail Account](#organization-gmail), below.

### Moving Its Codes to Your Phone { #organization-codes }

Do this when you take the account over, or when the person whose phone
gets its codes is leaving the exhibit, while they can still give you a
code. Install Duo Mobile on your phone
([Installing Duo Mobile](#install-duo)), sign in with the account
([Signing In](#signing-in)), then follow
[Moving the Codes to Another Phone](#new-phone), with your phone as the
new one. Then change the list's **GitHub's two-factor codes go to** line
to your name.

### Its Gmail Account { #organization-gmail }

GitHub sends this account's password resets to its Gmail address, so the
Gmail account matters as much. Google may also ask for a phone, on a new
computer. When you take it over, or the person whose phone the list
names is leaving:

1. Sign in at <https://myaccount.google.com> with the Gmail address and
   password from the list.
2. Press **Security & sign-in**. Under **How you sign in to Google**,
   press **Recovery phone**, then **Edit** beside the number, and give
   your own.
3. If **2-Step Verification** is on there too, open
   <https://myaccount.google.com/two-step-verification/authenticator>,
   press **Set up authenticator**, and follow the steps on the screen.
   Where it shows a QR code, add it to Duo Mobile, as for GitHub
   ([Two-Factor Codes on a Phone](#two-factor), below).
4. Change the list's **The email's recovery phone belongs to** line to
   your name.

Google's own steps:
[Recovery phone](https://support.google.com/accounts/answer/183723) and
[2-Step Verification](https://support.google.com/accounts/answer/185839).

### Its Recovery Codes

The list holds its **recovery codes**: each one signs in once, without
the phone (see [Signing In](#signing-in)). Delete each one from the list
once it is used. When few are left: signed in with the account,
**Settings**, **Password and authentication**, **View** beside
**Recovery codes**, then **Generate new recovery codes**. Put the new ones
in the list in place of the old ones, which stop working.

## Signing In and Opening the Organization { #signing-in }

1. Open <https://github.com/login>. If someone else is signed in on that
   computer, sign them out first (their picture at the top right, then
   **Sign out**), or use a private window.
2. Type the username or email address and the password, and press
   **Sign in**: the organization's own, from the password list, or your
   own.
3. GitHub then asks for a code:
    - **The organization's own account:** the code the Duo Mobile of the
      person the list names under **GitHub's two-factor codes go to**
      shows ([Signing In with a Code](#code-sign-in), below). Without
      them, use one of the list's recovery codes: under **More options**,
      press **2FA recovery code**, type it, and press **Verify**. Then
      delete it from the list.
    - **Your own account:** the code from your phone, or, if it says it
      has sent a code to your email, the code in that email.
4. Open <https://github.com/orbital-reach>. Its list of repositories shows
   the ones you can open. The password list, **passwords**, is there only
   for owners and for the people given it
   ([Giving Someone the Password List and Kit](#password-list)).

## Two-Factor Codes on a Phone { #two-factor }

**Two-factor authentication** means that signing in takes a code from a
phone as well as the password. GitHub requires it of many accounts,
owners of an organization with repositories among them, and gives 45 days
to turn it on once it asks. The organization's own account has it on
already. The steps here use **Duo Mobile**, a phone app that shows the
codes. Any app that makes six-digit sign-in codes works the same way.

### Installing Duo Mobile { #install-duo }

On the phone, open the **App Store** (iPhone) or **Google Play**
(Android), search for **Duo Mobile**, and install the one from **Duo
Security LLC**. It needs no account of its own.

### Turning On Two-Factor for an Account { #turning-on-two-factor }

For an account that does not have it yet, such as a new person's own. On
a computer, signed in to GitHub with that account:

1. Press your picture at the top right of any GitHub page, then
   **Settings**.
2. On the left, under **Access**, press **Password and authentication**.
3. Under **Two-factor authentication**, press **Enable two-factor
   authentication**. A square black-and-white pattern, a **QR code**,
   appears.
4. On the phone, open Duo Mobile, tap **Add**, then **Use QR code**, and
   point the phone's camera at the QR code. If it asks for a name, type
   **GitHub** and the account's username, and tap **Save**.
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

For a new phone, or to give the codes to someone else.

1. On the new phone, install Duo Mobile, if it does not have it:
   [Installing Duo Mobile](#install-duo), above.
2. On a computer, sign in to GitHub with the account whose codes are
   moving, and open **Settings**, then **Password and authentication**,
   as above.
3. Under **Two-factor methods**, beside **Authenticator app**, press
   **Edit**. If it shows a button of three dots instead, press it, then
   **Edit**.
4. On the new phone, add the QR code to Duo Mobile, as in step 4 of
   [Turning On Two-Factor for an Account](#turning-on-two-factor), and
   type its code under **Verify the code from the app**.
5. Press **Save**. The recovery codes stay the same.
6. Only then delete the GitHub account from Duo Mobile on the old phone.

GitHub's own steps:
[Changing your two-factor authentication method](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/changing-two-factor-authentication-delivery-methods-for-your-mobile-device).

## Accounts for More People { #a-github-account-for-each-person }

Whoever looks after the exhibit can use the organization's own account.
Anyone else who helps, such as a second teacher, gets a free GitHub
account of their own: <https://github.com/signup>. Never share the
organization's account with them: access is given, and taken away, one
account at a time. Ask them for their **username**, then give them the
password list (below), or make them an owner
([Handing On the Organization](#handing-on)).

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
5. GitHub sends them an invitation by email. They open it and accept it,
   signed in: until they do, the list will not open for them.
6. Ask them to open the list, signed in, to check.

**Keep at least two ways in**: the organization's own account, with its
recovery codes in the list, and at least one more person who can open
it. Owners can always open it, without these steps.

The organization's **Settings**, **Member privileges**, **Base
permissions** should say **No permission**. Otherwise every member of the
organization may be able to open the list, given it or not.

## Handing On the Organization { #handing-on }

When someone new takes over the exhibit, give them the organization's own
account: its sign-in from the list (or from
[davis420ben@gmail.com](mailto:davis420ben@gmail.com)). They then move its
codes and its Gmail's recovery phone to their own phone
([The Organization's Own Account](#organization-account)) while the
person handing over can still give them a code. If the person handing
over knew its passwords, the new one changes them and puts them in the
list: GitHub's under **Settings**, **Password and authentication**, and
the Gmail's on Google's **Security & sign-in** page.

To make someone with an account of their own an owner as well:

1. Signed in as an owner, open <https://github.com/orbital-reach>, and
   press **People**.
2. Press **Invite member**, type their username, and press **Invite**.
3. Under **Role in the organization**, choose **Owner**, then press
   **Send invitation**.
4. They accept the invitation from their email **within seven days**:
   after that it expires, and has to be sent again.
5. Ask them to open the password list, signed in, to check.

**A second owner besides the organization's own account** means one lost
phone or forgotten password does not lock everyone out. The repositories
stay where they are, and their addresses do not change. GitHub's own
steps:
[Inviting users to join your organization](https://docs.github.com/en/organizations/managing-membership-in-your-organization/inviting-users-to-join-your-organization)
and
[Maintaining ownership continuity for your organization](https://docs.github.com/en/organizations/managing-peoples-access-to-your-organization-with-roles/maintaining-ownership-continuity-for-your-organization).

## Letting Someone Change the Code or Manual { #code-and-manual }

The same steps as
[Giving Someone the Password List and Kit](#password-list), in the code's
repository, <https://github.com/orbital-reach/code>, or this manual's,
<https://github.com/orbital-reach/manual>, choosing **Write**. How to
change this manual is in its
[HOW-TO-EDIT](https://github.com/orbital-reach/manual/blob/main/HOW-TO-EDIT.md).
Signed in with the organization's own account, you can change them
already.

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
