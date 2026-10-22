from dataclasses import dataclass, field
from typing import Any, Optional
from unattend_my_iso.common.arg_base import ArgumentBase
from unattend_my_iso.common.const import (
    DEFAULT_DISK_RECIPE,
    DEFAULT_DOMAIN,
    DEFAULT_HOSTNAME,
    DEFAULT_KEYBOARD,
    DEFAULT_LOCALE,
    DEFAULT_NETMASK,
    DEFAULT_PASSWORD_CHARSET,
    DEFAULT_PASSWORD_CRYPTO,
    DEFAULT_PASSWORD_LENGTH,
    DEFAULT_PASSWORD_ROOT,
    DEFAULT_PASSWORD_USER,
    DEFAULT_SUBNET,
    DEFAULT_TIMEZONE,
    DEFAULT_USERNAME,
    DEFAULT_USERNAME_ROOT,
    DEFAULT_VGNAME,
    HOME,
    USER,
)


@dataclass
class EnvironmentArgs(ArgumentBase):
    env_args: dict[str, Any] = field(default_factory=lambda: {})


@dataclass
class RunArgs(ArgumentBase):
    vmname: str = "testvm"
    verbosity: int = 1
    disks: list[list[str]] = field(
        default_factory=lambda: [["disk1.qcow2", "256G", "hdd"]]
    )
    enable_logging: bool = True
    enable_monitor_socket: bool = False
    enable_audiodev: bool = False
    spice_port: int = -1
    secure_boot: bool = True
    uefi_boot: bool = True
    cdrom_boot: bool = True
    cdrom_boot_vanilla: bool = False

    vga_type: str = ""
    daemonize: bool = True
    generate_run_script: bool = True
    uefi_ovmf_vars: str = "/usr/share/OVMF/OVMF_VARS_4M.fd"
    uefi_ovmf_code: str = "/usr/share/OVMF/OVMF_CODE_4M.fd"
    uefi_ovmf_vars_ms: str = "/usr/share/OVMF/OVMF_VARS_4M.ms.fd"
    uefi_ovmf_code_ms: str = "/usr/share/OVMF/OVMF_CODE_4M.ms.fd"
    uplink_dev: str = ""
    net_ports: list[list[int]] = field(default_factory=lambda: [[]])
    net_devs: list[list[str]] = field(default_factory=lambda: [["nat"]])
    net_bridges: list[list[str]] = field(default_factory=lambda: [[]])
    res_cpu: int = 2
    res_mem: int = 2048
    net_prepare_fw: bool = True
    net_prepare_nics: bool = True
    net_prepare_bridges: bool = True
    clean_old_vm: bool = False
    build_homedir: str = HOME
    build_user: str = USER
    file_pid: str = "vm.pid"


@dataclass
class AddonArgsAnswerFile(ArgumentBase):
    answerfile_enabled: bool = True
    answerfile_enable_networking: bool = True
    answerfile_enable_dhcp: bool = True
    answerfile_enable_crypto: bool = False
    answerfile_enable_lvm: bool = False
    answerfile_confirm_partitioning: bool = True
    answerfile_confirm_final_reboot: bool = True
    answerfile_hook_dir_cdrom: str = "/umi"
    answerfile_hook_dir_target: str = "/opt/umi"
    answerfile_hook_filename: str = "postinstall/postinstall.bash"
    install_disk: str = ""
    locale_string: str = DEFAULT_LOCALE
    locale_multi: str = f"{DEFAULT_LOCALE}.UTF-8"
    locale_keyboard: str = DEFAULT_KEYBOARD
    host_name: str = DEFAULT_HOSTNAME
    host_domain: str = DEFAULT_DOMAIN
    net_dhcp: bool = False
    net_ip: str = f"{DEFAULT_SUBNET}.111"
    net_mask: str = DEFAULT_NETMASK
    net_gateway: str = f"{DEFAULT_SUBNET}.1"
    net_dns: str = f"{DEFAULT_SUBNET}.1"
    disk_password: str = DEFAULT_PASSWORD_CRYPTO
    disk_recipe: str = DEFAULT_DISK_RECIPE
    disk_recipe_custom: list = field(default_factory=lambda: [])
    disk_lvm_vg: str = DEFAULT_VGNAME
    time_utc: bool = True
    time_zone: str = DEFAULT_TIMEZONE
    time_ntp: bool = True
    user_root_enabled: bool = True
    user_root_name: str = DEFAULT_USERNAME_ROOT
    user_root_fullname: str = DEFAULT_USERNAME_ROOT
    user_root_pw: str = DEFAULT_PASSWORD_ROOT
    user_other_enabled: bool = True
    user_other_name: str = DEFAULT_USERNAME
    user_other_fullname: str = DEFAULT_USERNAME
    user_other_pw: str = DEFAULT_PASSWORD_USER
    additional_users: list[str] = field(default_factory=lambda: [])
    sudo_users: list[str] = field(default_factory=lambda: [])
    deployment_users: list[str] = field(default_factory=lambda: [])
    admin_users: list[str] = field(default_factory=lambda: [])
    config_users: list[str] = field(default_factory=lambda: [])
    admin_group_name: str = "admin"
    config_group_name: str = "config"
    user_group_name: str = "users"
    packages_install: list[str] = field(default_factory=lambda: [])
    grub_install_device: str = ""
    grub_iso_device: str = "(cd0)"
    ssh_installation_enabled: bool = False
    ssh_installation_breakpoint_pre: str = ""
    ssh_installation_breakpoint_post: str = ""
    ssh_installation_password: str = "installerpass"
    preseed_commands_early: list[str] = field(default_factory=lambda: [])
    preseed_commands_late: list[str] = field(default_factory=lambda: [])
    include_anna_packages: list[str] = field(default_factory=lambda: [])
    include_git_repositories: list[str] = field(default_factory=lambda: [])
    include_offline_packages: list[str] = field(default_factory=lambda: [
        "vlan",
        "ifenslave",
        "isc-dhcp-client",
        "vim",
        "vim-runtime",
        "net-tools",
        "bridge-utils",
        "firmware-bnx2",
        "firmware-bnx2x",
        "adduser",
        "libpcap0.8t64",
        "libssl3t64",
        "tcpdump",
        "sudo",
        "acl",
        "python3"
    ])


@dataclass
class AddonArgsSsh(ArgumentBase):
    ssh_enabled: bool = True
    keygen: bool = False
    config_client: str = "ssh_config"
    config_daemon: str = "sshd_config"
    config_auth: str = "authorized_keys"
    config_auth_append: str = ""
    config_auth_append_deployment: bool = False
    config_key: str = ""


@dataclass
class AddonArgsCloudInit(ArgumentBase):
    ci_enabled: bool = True
    ci_users: list[list] = field(default_factory=lambda: [])
    ci_runcmd: list[str] = field(default_factory=lambda: [])
    ci_writefiles: list = field(default_factory=lambda: [])
    ci_hostname: str = "CIHOST"
    ci_diskname: str = "cloudinit.raw"
    ci_uuid: str = "12345-abcde-67890-fghij"


@dataclass
class AddonArgsLiveBoot(ArgumentBase):
    live_enabled: bool = False
    live_boot_type: str = ""
    live_boot_username: str = ""
    live_squashfs_motdfile: str = ""
    live_initrd_list: list[str] = field(
        default_factory=lambda: [
            "live"
        ]
    )
    live_squashfs_execute: list[str] = field(default_factory=lambda: [])
    live_copy_umidir: bool = True
    live_copy_launchers: list[str] = field(default_factory=lambda: [])
    live_copy_scripts: list[str] = field(default_factory=lambda: [])
    zfs_name: str = "debianzfs"
    zfs_bpool: list[str] = field(default_factory=lambda: ["bpool", "mirror"])
    zfs_rpool: list[str] = field(default_factory=lambda: ["rpool", "mirror"])
    zfs_opool: list[str] = field(default_factory=lambda: ["opool", "mirror"])
    zfs_disks_main: list[str] = field(default_factory=lambda: [])
    zfs_disks_optional: list[str] = field(default_factory=lambda: [])
    zfs_disks_special_main: list[str] = field(default_factory=lambda: [])
    zfs_disks_special_optional: list[str] = field(default_factory=lambda: [])
    zfs_datasets: list[list[str]] = field(default_factory=lambda: [])
    zfs_props_pool: list[str] = field(
        default_factory=lambda: ["ashift=12", "autotrim=on"])
    zfs_props_zfs: list[str] = field(default_factory=lambda: [
        "acltype=posixacl",
        "xattr=sa",
        "relatime=on",
        "normalization=formD",
        "mountpoint=none",
    ])


@dataclass
class AddonArgsPostinstall(ArgumentBase):
    postinstall_enabled: bool = True
    enable_grub_theme: bool = True
    create_config: bool = True
    bash_aliases: str = ".bash_aliases"
    auto_updates: bool = False
    password_generate: bool = False
    password_length: int = DEFAULT_PASSWORD_LENGTH
    password_charset: str = DEFAULT_PASSWORD_CHARSET
    cronjobs: list[str] = field(default_factory=lambda: [])
    joblist_early: list[str] = field(default_factory=lambda: [])
    joblist_late: list[str] = field(default_factory=lambda: [])
    copy_additional_scripts: list[str] = field(default_factory=lambda: [])
    exec_additional_scripts: list[str] = field(default_factory=lambda: [])


@dataclass
class AddonArgsGrub(ArgumentBase):
    grub_enabled: bool = True
    grub_theme: str = "default"
    grub_icons: str = ""
    initrd_list: list[str] = field(
        default_factory=lambda: [
            "install.amd",
            # "install.amd/gtk",
            # "install",
            # "install/gtk",
            # "live"
        ]
    )
    grub_kernel_lvm_alt1: str = ""
    grub_kernel_lvm_alt2: str = ""
    sleeptime: int = 0
    timeout: int = -1


@dataclass
class AddonArgsUser(ArgumentBase):
    user_enabled: bool = True
    default_user_dir: str = DEFAULT_USERNAME


@dataclass
class AddonArgsCmd(ArgumentBase):
    cmd_enabled: bool = True
    cmd: str = ""
    cmds: list = field(default_factory=lambda: [])


@dataclass
class AddonArgs:
    answerfile: AddonArgsAnswerFile
    ssh: AddonArgsSsh
    grub: AddonArgsGrub
    user: AddonArgsUser
    postinstall: AddonArgsPostinstall
    cmd: AddonArgsCmd
    cloudinit: AddonArgsCloudInit
    live: AddonArgsLiveBoot

    def get_env_vars(self) -> list[str]:
        result = [
            *(self.answerfile.get_env_vars_bash()),
            *(self.ssh.get_env_vars_bash()),
            *(self.user.get_env_vars_bash()),
            *(self.grub.get_env_vars_bash()),
            *(self.postinstall.get_env_vars_bash()),
            *(self.cmd.get_env_vars_bash()),
            *(self.cloudinit.get_env_vars_bash()),
            *(self.live.get_env_vars_bash()),
        ]
        return result


@dataclass
class TargetArgs(ArgumentBase):
    file_prefix: str = "umi_"
    file_extension: str = "iso"
    file_mbr: str = "/usr/lib/ISOLINUX/isohdpfx.bin"
    template: str = "win11"
    template_overlay: str = ""
    proctype: str = "build_all"
    work_path: str = ""


def get_group_arguments(name: str) -> Optional[Any]:
    if name == "target":
        return TargetArgs()
    elif name == "env":
        return EnvironmentArgs()
    elif name == "run":
        return RunArgs()
    elif name == "addon_ssh":
        return AddonArgsSsh()
    elif name == "addon_grub":
        return AddonArgsGrub()
    elif name == "addon_cmd":
        return AddonArgsCmd()
    elif name == "addon_user":
        return AddonArgsUser()
    elif name == "addon_postinstall":
        return AddonArgsPostinstall()
    elif name == "addon_answerfile":
        return AddonArgsAnswerFile()
    elif name == "addon_cloudinit":
        return AddonArgsCloudInit()
    elif name == "addon_live":
        return AddonArgsLiveBoot()
    return None
