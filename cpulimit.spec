%define _enable_debug_packages %{nil}
%define debug_package %{nil}
Name:		cpulimit
Version:	3.2
Release:	1
Summary:	CPU Usage Limiter
URL:		https://github.com/opsengine/cpulimit
# LimitCPU 3.2, the continuation of cpulimit. Debian snapshot of that release:
# https://snapshot.debian.org/file/c5fb254a5d92d5f6941b0ee9ab82c6749c2617bd
Source0:	cpulimit-%{version}.tar.gz
License:	GPLv2+
Group:		Monitoring

BuildRequires:	make
%description
cpulimit is a simple program that attempts to limit the cpu usage of a
process (expressed in percentage, not in cpu time). This is useful to
control batch jobs, when you don't want they eat too much cpu. It does
not act on the nice value or other scheduling priority stuff, but on
the real cpu usage. Also, it is able to adapt itself to the overall
system load, dynamically and quickly.

%prep
%setup -q

%build
%make

%install
%make install PREFIX=%{buildroot}%{_prefix}

%files
%doc README CHANGELOG
%{_bindir}/%{name}
%{_mandir}/man1/cpulimit.1*

