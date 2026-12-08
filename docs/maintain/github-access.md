# GitHub Access

The exhibit's code, this manual, its password list and its station kit
are kept on **GitHub**, a website that stores files and every change made
to them. They belong to one GitHub **organization**, **orbital-reach**:
<https://github.com/orbital-reach>. This page says who can open each one,
how to let a new person in, and how to hand the whole organization on to
whoever looks after the exhibit next.

!!! danger "The password list opens the whole exhibit"
    Whoever is given the passwords repository can read every password,
    and download the station kit. With the kit's passphrase from the list,
    they can switch the exhibit's smart plugs and log in to its arm. Give
    it only to people who look after the exhibit.

!!! warning "Not yet tried"
    Nobody has yet followed these steps on the orbital-reach organization.
    The button names are from GitHub's own help pages, linked below. If
    GitHub's pages differ from this one, follow GitHub's help pages; if
    they do not help, see [Getting Help](../fix/index.md#when-to-call-for-help).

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
their **username**.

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

**Keep at least two owners**, so that one lost account does not lock
everyone out. Only then should the person handing over leave. The
repositories stay where they are, and their addresses do not change.
GitHub's own steps:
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

## Taking Access Away

1. Open the repository, and press **Settings**, then
   **Collaborators & teams**.
2. Press **Remove** beside their name.

An owner is taken off on the organization's page instead: **People**,
tick their name, then **Remove from organization** and **Remove members**.
Taking someone off does not take back what they have already read or
downloaded.
