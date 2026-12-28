%define debug_package %{nil}
%define __strip /bin/true

%global forgeurl https://github.com/VictoriaMetrics/VictoriaLogs
Name:     VictoriaLogs
Version:  1.56.0
%forgemeta
Release:  %autorelease
Summary:  High-performance, cost-effective and scalable logs storage.
License:  Apache-2.0
URL:      https://victoriametrics.com/
Source:  %{forgesource}
Source100: victoria-logs.service
Source200: victoria-logs.sysusers
Source300: victoria-logs.sysconfig
Source500: victoria-logs-start.sh
BuildRequires:  gcc
BuildRequires:  golang
BuildRequires:  make
BuildRequires:  systemd-rpm-macros

%description
High-performance, cost-effective and scalable logs storage.

%prep
%forgesetup

%build
make BUILDINFO_TAG=%{version} victoria-logs vlogscli vlagent

%post
%systemd_post victoria-logs.service

%preun
%systemd_preun victoria-logs.service

%postun
%systemd_postun_with_restart victoria-logs.service

%install
%{__install} -m 0644 -v -D -t %{buildroot}%{_unitdir} %{SOURCE100}
%{__install} -p -D -m 0755 %{SOURCE500} %{buildroot}%{_libexecdir}/victoria-logs/start

%{__install} -m 0755 -v -D -t %{buildroot}%{_bindir} bin/victoria-logs bin/vlogscli bin/vlagent
%{__install} -p -D -m 0644 %{SOURCE200} %{buildroot}%{_sysusersdir}/victoria-logs.conf

%{__install} -d -m 0755 %{buildroot}%{_sharedstatedir}/victoria-logs

%{__install} -p -D -m 644 %{SOURCE300} %{buildroot}%{_sysconfdir}/sysconfig/victoria-logs

%files
%{_sysusersdir}/victoria-logs.conf
%{_unitdir}/victoria-logs.service
%{_libexecdir}/victoria-logs/
%{_bindir}/victoria-logs
%{_bindir}/vlogscli
%{_bindir}/vlagent
%dir %attr(-,victoria-logs,victoria-logs) %{_sharedstatedir}/victoria-logs
%config(noreplace) %{_sysconfdir}/sysconfig/victoria-logs

%license LICENSE
%doc README.md

%changelog
%autochangelog
