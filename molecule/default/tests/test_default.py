import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_git_installed(host):
    pkg = host.package('git')

    assert pkg.is_installed


def test_lynis_binary_present(host):
    f = host.file('/usr/local/lynis/lynis')

    assert f.exists
    assert f.user == 'root'


def test_lynis_symlink_present(host):
    link = host.file('/usr/bin/lynis')

    assert link.is_symlink
