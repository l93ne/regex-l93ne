Name: regex-l93ne
Version: 1.0
Release: alt1
Summary: Line filter and group printer based on POSIX extended regular expressions
License: GPL-3.0-or-later
Group: Text tools
Source: %name-%version.tar

%description
rgrep prints input lines matching a POSIX extended regular expression,
like grep -E. rgroups additionally prints every group of the match with
its start and end positions.

%prep
%setup

%build
%make_build CFLAGS="%optflags"

%install
%makeinstall_std BINDIR=%_bindir

%check
make check

%files
%_bindir/rgrep
%_bindir/rgroups

%changelog
* Fri Dec 18 2026 l93ne <l93ne@altlinux.org> 1.0-alt1
- Initial build.
