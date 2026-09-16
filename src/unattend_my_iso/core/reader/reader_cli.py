import argparse
import textwrap
from typing import Any, Optional
from unattend_my_iso.common.args import (
    AddonArgsAnswerFile,
    AddonArgsCloudInit,
    AddonArgsCmd,
    AddonArgsGrub,
    AddonArgsLiveBoot,
    AddonArgsPostinstall,
    AddonArgsSsh,
    AddonArgsUser,
    EnvironmentArgs,
    RunArgs,
    TargetArgs,
)


class CommandlineReader:
    def _create_cli_parser(self) -> argparse.ArgumentParser:
        p = argparse.ArgumentParser(
            prog="PROG",
            usage="%(prog)s [options]",
            formatter_class=argparse.RawTextHelpFormatter,
            description=textwrap.dedent(
                "Builds and runs unattended iso images"),
            epilog="""\
    Examples:
    --------------------------------------------------

    Build ISO with template debian12:
        python3 -m src.unattend_my_iso.main -tt debian12
        -> PARAM: targetArgs.template STRING
    
    Build ISO with all overlays (*):
        python3 -m src.unattend_my_iso.main -tt debian12 -to "*"
        -> PARAM: targetArgs.overlay STRING
    
    Build ISO with 3 overlays (foo, bar and baz):
        python3 -m src.unattend_my_iso.main -tt debian12 -to "foo,bar,baz"
        -> PARAM: targetArgs.overlay STRING

    Build ISO manually:
        python3 -m src.unattend_my_iso.main -tt debian12 -tp extract
        python3 -m src.unattend_my_iso.main -tt debian12 -tp addons
        python3 -m src.unattend_my_iso.main -tt debian12 -tp irmod
        python3 -m src.unattend_my_iso.main -tt debian12 -tp iso
        -> PARAM: targetArgs.processor STRING

    Run ISO:
        python3 -m src.unattend_my_iso.main -tt debian12 -rov true -rD true -tp vm_start
        python3 -m src.unattend_my_iso.main -tt debian12 -rov true -rD true -tp vm_stop
        -> PARAM: targetArgs.processor STRING
        -> PARAM: runArgs.daemonize BOOLEAN
        -> PARAM: runArgs.clean_old_vm BOOLEAN

    Networking:
        python3 -m src.unattend_my_iso.main -tt debian12 -tp net_start
        python3 -m src.unattend_my_iso.main -tt debian12 -tp net_stop
        -> PARAM: targetArgs.processor STRING

    Working Directory:
        python3 -m src.unattend_my_iso.main -tt debian12 -tw /etc/umi
        -> PARAM: targetArgs.work_dir STRING

    Long parameter versions:
        python3 -m src.unattend_my_iso.main --template debian12
        -> PARAM: targetArgs.template STRING

    Verbosity:
        python3 -m src.unattend_my_iso.main -rv 3
        -> PARAM: RunArgs.verbosity INTEGER

            """,
        )
        return p

    def _create_cli_parser_all(self) -> argparse.ArgumentParser:
        p = self._create_cli_parser()
        self._create_parser_args_run(p)
        self._create_parser_args_target(p)
        self._create_parser_args_addon_answerfile(p)
        self._create_parser_args_addon_postinst(p)
        self._create_parser_args_addon_grub(p)
        self._create_parser_args_addon_ssh(p)
        self._create_parser_args_addon_user(p)
        self._create_parser_args_addon_cmd(p)
        self._create_parser_args_addon_cloudinit(p)
        self._create_parser_args_addon_live(p)
        return p

    def _create_cli_parser_group(self, name: str) -> argparse.ArgumentParser:
        p = self._create_cli_parser()
        if name == "run":
            self._create_parser_args_run(p)
        elif name == "env":
            self._create_parser_args_env(p)
        elif name == "target":
            self._create_parser_args_target(p)
        elif name == "addon_grub":
            self._create_parser_args_addon_grub(p)
        elif name == "addon_ssh":
            self._create_parser_args_addon_ssh(p)
        elif name == "addon_user":
            self._create_parser_args_addon_user(p)
        elif name == "addon_cmd":
            self._create_parser_args_addon_cmd(p)
        elif name == "addon_postinstall":
            self._create_parser_args_addon_postinst(p)
        elif name == "addon_answerfile":
            self._create_parser_args_addon_answerfile(p)
        elif name == "addon_cloudinit":
            self._create_parser_args_addon_cloudinit(p)
        elif name == "addon_live":
            self._create_parser_args_addon_live(p)
        return p

    def _create_parser_args_addon_grub(self, p: argparse.ArgumentParser):
        group_target = p.add_argument_group(
            "AddonArgsGrub",
            description="Defines the arguments for the iso bootloader grub",
        )
        group_target.add_argument(
            "-ge",
            "--grub_enabled",
            type=str,
            default=None,
            help="Enable or disable grub addon (true or false)",
        )
        group_target.add_argument(
            "-gT",
            "--grub_theme",
            type=str,
            default=None,
            help="Theme name for grub",
        )
        group_target.add_argument(
            "-gI",
            "--grub_icons",
            type=str,
            default=None,
            help="Icon theme name for grub",
        )
        group_target.add_argument(
            "-gi",
            "--initrd_list",
            type=list,
            default=None,
            help="List of inird to modify",
        )
        group_target.add_argument(
            "-gs",
            "--sleeptime",
            type=int,
            default=None,
            help="List of inird to modify",
        )
        group_target.add_argument(
            "-gt",
            "--timeout",
            type=int,
            default=None,
            help="List of inird to modify",
        )
        group_target.add_argument(
            "-gkla1",
            "--grub_kernel_lvm_alt1",
            type=int,
            default=None,
            help="Custom LVM Kernel 1",
        )
        group_target.add_argument(
            "-gkla2",
            "--grub_kernel_lvm_alt2",
            type=int,
            default=None,
            help="Custom LVM Kernel 2",
        )

    def _create_parser_args_addon_postinst(self, p: argparse.ArgumentParser):
        group_target = p.add_argument_group(
            "AddonArgsPostinstall",
            description="Defines the arguments for the postinstaller",
        )
        group_target.add_argument(
            "-pe",
            "--postinstall_enabled",
            type=str,
            default=None,
            help="Enable or disable postinstall addon (true or false)",
        )
        group_target.add_argument(
            "-pg",
            "--enable_grub_theme",
            type=str,
            default=None,
            help="Enable or disable grub theme in the target installation (true or false)",
        )
        group_target.add_argument(
            "-pc",
            "--create_config",
            type=str,
            default=None,
            help="Enable or disable a config to be copied into the target (true or false)",
        )
        group_target.add_argument(
            "-pba",
            "--bash_aliases",
            type=str,
            default=None,
            help="Copy .bash_aliases file into users",
        )
        group_target.add_argument(
            "-pau",
            "--auto_updates",
            type=int,
            default=None,
            help="Configures apt for auto updates",
        )
        group_target.add_argument(
            "-ppg",
            "--password_generate",
            type=int,
            default=None,
            help="Generate new initial passwords",
        )
        group_target.add_argument(
            "-pcj",
            "--cronjobs",
            type=int,
            default=None,
            help="Length of generated password",
        )
        group_target.add_argument(
            "-ppl",
            "--password_length",
            type=int,
            default=None,
            help="Length of generated password",
        )
        group_target.add_argument(
            "-ppc",
            "--password_charset",
            type=str,
            default=None,
            help="Charset to use for passwords",
        )
        group_target.add_argument(
            "-pje",
            "--joblist_early",
            type=str,
            default=None,
            help="Jobs to execute before copied scripts",
        )
        group_target.add_argument(
            "-pjl",
            "--joblist_late",
            type=str,
            default=None,
            help="Jobs to execute after copied scripts",
        )
        group_target.add_argument(
            "-pa",
            "--copy_additional_scripts",
            type=str,
            default=None,
            help="Copies additional scripts (list)",
        )
        group_target.add_argument(
            "-px",
            "--exec_additional_scripts",
            type=str,
            default=None,
            help="Copies additional scripts (list)",
        )

    def _create_parser_args_addon_ssh(self, p: argparse.ArgumentParser):
        group_target = p.add_argument_group(
            "AddonArgsSsh",
            description="Defines the arguments for the ssh addon",
        )
        group_target.add_argument(
            "-se",
            "--ssh_enabled",
            type=str,
            default=None,
            help="Enable or disable ssh addon (true or false)",
        )
        group_target.add_argument(
            "-sK",
            "--keygen",
            type=str,
            default=None,
            help="Enable or disable keygen option (true or false)",
        )
        group_target.add_argument(
            "-sc",
            "--config_client",
            type=str,
            default=None,
            help="Name of copied client config",
        )
        group_target.add_argument(
            "-sd",
            "--config_daemon",
            type=str,
            default=None,
            help="Name of copied daemon config",
        )
        group_target.add_argument(
            "-sa",
            "--config_auth",
            type=str,
            default=None,
            help="Name of copied authorization file",
        )
        group_target.add_argument(
            "-sA",
            "--config_auth_append",
            type=str,
            default=None,
            help="Name of file which is appended to authorization file",
        )
        group_target.add_argument(
            "-sAP",
            "--config_auth_append_deployment",
            type=bool,
            default=None,
            help="Appends deployment pubkeys to authorized_keys",
        )
        group_target.add_argument(
            "-sk",
            "--config_key",
            type=str,
            default=None,
            help="Name of keyfile being copied into target",
        )

    def _create_parser_args_addon_user(self, p: argparse.ArgumentParser):
        group_target = p.add_argument_group(
            "AddonArgUser",
            description="Defines the arguments for the user addon",
        )
        group_target.add_argument(
            "-ue",
            "--user_enabled",
            type=str,
            default=None,
            help="Enable or disable user addon (true or false)",
        )
        group_target.add_argument(
            "-udud",
            "--default_user_dir",
            type=str,
            default=None,
            help="The default username",
        )

    def _create_parser_args_addon_cmd(self, p: argparse.ArgumentParser):
        group_target = p.add_argument_group(
            "AddonArgsCmd",
            description="Defines the arguments for the cmd addon",
        )
        group_target.add_argument(
            "-ce",
            "--cmd_enabled",
            type=str,
            default=None,
            help="Enable or disable cmd addon (true or false)",
        )
        group_target.add_argument(
            "-cc",
            "--cmd",
            type=str,
            default=None,
            help="Command to be executed",
        )
        group_target.add_argument(
            "-cC",
            "--cmds",
            type=list,
            default=None,
            help="Commands to be executed",
        )

    def _create_parser_args_addon_cloudinit(self, p: argparse.ArgumentParser):
        group_target = p.add_argument_group(
            "AddonArgsCloudInit",
            description="Defines the arguments for CloudInit",
        )
        group_target.add_argument(
            "-CIe",
            "--ci_enabled",
            type=str,
            default=None,
            help="Enable or disable cloudinit addon (true or false)",
        )
        group_target.add_argument(
            "-CIU",
            "--ci_uuid",
            type=str,
            default=None,
            help="The uuid for the cloudinit iso",
        )
        group_target.add_argument(
            "-CIh",
            "--ci_hostname",
            type=str,
            default=None,
            help="The hostname of the guest",
        )
        group_target.add_argument(
            "-CId",
            "--ci_diskname",
            type=str,
            default=None,
            help="The name of the disk",
        )
        group_target.add_argument(
            "-CIu",
            "--ci_users",
            type=str,
            default=None,
            help="The list of users",
        )
        group_target.add_argument(
            "-CIr",
            "--ci_runcmd",
            type=str,
            default=None,
            help="The command to run",
        )
        group_target.add_argument(
            "-CIw",
            "--ci_writefiles",
            type=str,
            default=None,
            help="The list of files to write",
        )

    def _create_parser_args_addon_live(self, p: argparse.ArgumentParser):
        group_target = p.add_argument_group(
            "AddonArgsLiveBoot",
            description="Defines the arguments for LiveBoot",
        )
        group_target.add_argument(
            "-lle",
            "--live_enabled",
            type=bool,
            default=None,
            help="Enable or disable liveboot addon (true or false)",
        )
        group_target.add_argument(
            "-llbt",
            "--live_boot_type",
            type=str,
            default=None,
            help="Boot type",
        )
        group_target.add_argument(
            "-lsm",
            "--live_squashfs_motdfile",
            type=str,
            default=None,
            help="Motd file to deploy into live system",
        )
        group_target.add_argument(
            "-llbu",
            "--live_boot_username",
            type=str,
            default=None,
            help="Deploy config to specified username (Default: '')",
        )
        group_target.add_argument(
            "-llil",
            "--live_initrd_list",
            type=list,
            default=None,
            help="List of inird to modify (live)",
        )
        group_target.add_argument(
            "-llcl",
            "--live_copy_launchers",
            type=list,
            default=None,
            help="List of launchers to copy",
        )
        group_target.add_argument(
            "-llcs",
            "--live_copy_scripts",
            type=list,
            default=None,
            help="List of scripts to copy",
        )
        group_target.add_argument(
            "-lsq",
            "--live_squashfs_execute",
            type=list,
            default=None,
            help="List of scripts to execute in squashfs image",
        )
        group_target.add_argument(
            "-llcu",
            "--live_copy_umidir",
            type=str,
            default=None,
            help="Copies umi dir to live imagee if enabled",
        )
        group_target.add_argument(
            "-lzn",
            "--zfs_name",
            type=str,
            default=None,
            help="Name of the zfs deployment",
        )
        group_target.add_argument(
            "-lzdm",
            "--zfs_disks_main",
            type=list,
            default=None,
            help="List of main disks",
        )
        group_target.add_argument(
            "-lzdo",
            "--zfs_disks_optional",
            type=list,
            default=None,
            help="List of optional disks",
        )
        group_target.add_argument(
            "-lzdsm",
            "--zfs_disks_special_main",
            type=list,
            default=None,
            help="List of main special disks",
        )
        group_target.add_argument(
            "-lzdso",
            "--zfs_disks_special_optional",
            type=list,
            default=None,
            help="List of optional special disks",
        )
        group_target.add_argument(
            "-lzb",
            "--zfs_bpool",
            type=list,
            default=None,
            help="List of bpool parameters (name, mode)",
        )
        group_target.add_argument(
            "-lzr",
            "--zfs_rpool",
            type=list,
            default=None,
            help="List of rpool parameters (name, mode)",
        )
        group_target.add_argument(
            "-lzo",
            "--zfs_opool",
            type=list,
            default=None,
            help="List of opool parameters (name, mode)",
        )
        group_target.add_argument(
            "-lzd",
            "--zfs_datasets",
            type=list,
            default=None,
            help="List of list of zfs arguments (name, mountpoint, label)",
        )
        group_target.add_argument(
            "-lzpp",
            "--zfs_props_pool",
            type=list,
            default=None,
            help="List of pool properties",
        )
        group_target.add_argument(
            "-lzpz",
            "--zfs_props_zfs",
            type=list,
            default=None,
            help="List of zfs properties",
        )

    def _create_parser_args_addon_answerfile(self, p: argparse.ArgumentParser):
        group_target = p.add_argument_group(
            "AddonArgsAnswerfile",
            description="Defines the arguments for the answerfile",
        )
        group_target.add_argument(
            "-ae",
            "--answerfile_enabled",
            type=str,
            default=None,
            help="Enable or disable answerfile addon (true or false)",
        )
        group_target.add_argument(
            "-aEn",
            "--answerfile_enable_networking",
            type=str,
            default=None,
            help="Enable or disable networking during isntallation",
        )
        group_target.add_argument(
            "-aEd",
            "--answerfile_enable_dhcp",
            type=str,
            default=None,
            help="Enable or disable dhcp during isntallation",
        )
        group_target.add_argument(
            "-aEc",
            "--answerfile_enable_crypto",
            type=str,
            default=None,
            help="Enable or disable disk encryption",
        )
        group_target.add_argument(
            "-aEl",
            "--answerfile_enable_lvm",
            type=str,
            default=None,
            help="Enable or disable lvm",
        )
        group_target.add_argument(
            "-aECp",
            "--answerfile_confirm_partitioning",
            type=str,
            default=None,
            help="Confirms partitioning",
        )
        group_target.add_argument(
            "-aECr",
            "--answerfile_confirm_final_reboot",
            type=str,
            default=None,
            help="Confirms final reboot",
        )
        group_target.add_argument(
            "-aHc",
            "--answerfile_hook_dir_cdrom",
            type=str,
            default=None,
            help="Hook dir for cdrom",
        )
        group_target.add_argument(
            "-aHt",
            "--answerfile_hook_dir_target",
            type=str,
            default=None,
            help="Hook dir for target",
        )
        group_target.add_argument(
            "-aHf",
            "--answerfile_hook_filename",
            type=str,
            default=None,
            help="Hook filename",
        )
        group_target.add_argument(
            "-asie",
            "--ssh_installation_enabled",
            type=str,
            default=None,
            help="Enable SSH installation",
        )
        group_target.add_argument(
            "-asip",
            "--ssh_installation_password",
            type=str,
            default=None,
            help="The password to use for SSH authentication (during installation)",
        )
        group_target.add_argument(
            "-asibpr",
            "--ssh_installation_breakpoint_pre",
            type=str,
            default=None,
            help="The component which network-installation should preceed",
        )
        group_target.add_argument(
            "-asibpo",
            "--ssh_installation_breakpoint_post",
            type=str,
            default=None,
            help="The component which network-installation should follow",
        )
        group_target.add_argument(
            "-aid",
            "--install_disk",
            type=str,
            default=None,
            help="The disk to force installation to",
        )
        group_target.add_argument(
            "-alm",
            "--locale_multi",
            type=str,
            default=None,
            help="The locale to use",
        )
        group_target.add_argument(
            "-als",
            "--locale_string",
            type=str,
            default=None,
            help="The locale string to use",
        )
        group_target.add_argument(
            "-alk",
            "--locale_keyboard",
            type=str,
            default=None,
            help="The keyboard layout to use",
        )
        group_target.add_argument(
            "-ahn",
            "--host_name",
            type=str,
            default=None,
            help="The hostname to use",
        )
        group_target.add_argument(
            "-ahd",
            "--host_domain",
            type=str,
            default=None,
            help="The domain to use",
        )
        group_target.add_argument(
            "-anD",
            "--net_dhcp",
            type=str,
            default=None,
            help="Enables or disables dhcp (true or false)",
        )
        group_target.add_argument(
            "-ani",
            "--net_ip",
            type=str,
            default=None,
            help="The ip to use",
        )
        group_target.add_argument(
            "-anm",
            "--net_mask",
            type=str,
            default=None,
            help="The netmask to use",
        )
        group_target.add_argument(
            "-ang",
            "--net_gateway",
            type=str,
            default=None,
            help="The gateway to use",
        )
        group_target.add_argument(
            "-and",
            "--net_dns",
            type=str,
            default=None,
            help="The dns to use",
        )
        group_target.add_argument(
            "-adp",
            "--disk_password",
            type=str,
            default=None,
            help="The crypto password to use",
        )
        group_target.add_argument(
            "-adr",
            "--disk_recipe",
            type=str,
            default=None,
            help="The recipe to use for disk partitions",
        )
        group_target.add_argument(
            "-adrc",
            "--disk_recipe_custom",
            type=list,
            default=None,
            help="The custom recipe to use for disk partitions",
        )
        group_target.add_argument(
            "-adl",
            "--disk_lvm_vg",
            type=str,
            default=None,
            help="The name of the lvm volume group",
        )
        group_target.add_argument(
            "-atu",
            "--time_utc",
            type=str,
            default=None,
            help="Use UTC clock (true or false)",
        )
        group_target.add_argument(
            "-atz",
            "--time_zone",
            type=str,
            default=None,
            help="The timezone to use",
        )
        group_target.add_argument(
            "-atn",
            "--time_ntp",
            type=str,
            default=None,
            help="Use NTP synchronization (true or false)",
        )
        group_target.add_argument(
            "-aure",
            "--user_root_enabled",
            type=str,
            default=None,
            help="Enable root user (true or false)",
        )
        group_target.add_argument(
            "-aurn",
            "--user_root_name",
            type=str,
            default=None,
            help="The root name to use",
        )
        group_target.add_argument(
            "-aurf",
            "--user_root_fullname",
            type=str,
            default=None,
            help="The root fullname to use",
        )
        group_target.add_argument(
            "-aurp",
            "--user_root_pw",
            type=str,
            default=None,
            help="The root password to use",
        )
        group_target.add_argument(
            "-auoe",
            "--user_other_enabled",
            type=str,
            default=None,
            help="Enable other user (true or false)",
        )
        group_target.add_argument(
            "-auon",
            "--user_other_name",
            type=str,
            default=None,
            help="The other user name to use",
        )
        group_target.add_argument(
            "-auof",
            "--user_other_fullname",
            type=str,
            default=None,
            help="The other user fullname to use",
        )
        group_target.add_argument(
            "-auop",
            "--user_other_pw",
            type=str,
            default=None,
            help="The other user password to use",
        )
        group_target.add_argument(
            "-api",
            "--packages_install",
            type=str,
            default=None,
            help="The packages to install",
        )
        group_target.add_argument(
            "-aAu",
            "--additional_users",
            type=str,
            default=None,
            help="Additional users to add",
        )
        group_target.add_argument(
            "-asu",
            "--sudo_users",
            type=str,
            default=None,
            help="Additional users to add",
        )
        group_target.add_argument(
            "-adu",
            "--deployment_users",
            type=str,
            default=None,
            help="Additional users to add",
        )
        group_target.add_argument(
            "-aau",
            "--admin_users",
            type=str,
            default=None,
            help="Additional users to add as admins",
        )
        group_target.add_argument(
            "-acu",
            "--config_users",
            type=str,
            default=None,
            help="Additional users to add as config users",
        )
        group_target.add_argument(
            "-aagn",
            "--admin_group_name",
            type=str,
            default=None,
            help="name of the admin group",
        )
        group_target.add_argument(
            "-acgn",
            "--config_group_name",
            type=str,
            default=None,
            help="name of the config group",
        )
        group_target.add_argument(
            "-augn",
            "--user_group_name",
            type=str,
            default=None,
            help="name of the admin group",
        )
        group_target.add_argument(
            "-ag",
            "--grub_install_device",
            type=str,
            default=None,
            help="The device to install grub to",
        )
        group_target.add_argument(
            "-agid",
            "--grub_iso_device",
            type=str,
            default=None,
            help="The device from which grub boots",
        )
        group_target.add_argument(
            "-apce",
            "--preseed_commands_early",
            type=str,
            default=None,
            help="The early commands to execute",
        )
        group_target.add_argument(
            "-apcl",
            "--preseed_commands_late",
            type=str,
            default=None,
            help="The late commands to execute",
        )
        group_target.add_argument(
            "-aiap",
            "--include_anna_packages",
            type=str,
            default=None,
            help="The packages to include via anna-install",
        )
        group_target.add_argument(
            "-aiop",
            "--include_offline_packages",
            type=str,
            default=None,
            help="The packages to include",
        )
        group_target.add_argument(
            "-aigr",
            "--include_git_repositories",
            type=str,
            default=None,
            help="The packages to include",
        )

    def _create_parser_args_run(self, p: argparse.ArgumentParser):
        group_target = p.add_argument_group(
            "RunArgs",
            description="Defines the arguments for running a vm",
        )
        group_target.add_argument(
            "-rel",
            "--enable_logging",
            type=str,
            default=None,
            help="Enables logging to vm folder",
        )
        group_target.add_argument(
            "-rea",
            "--enable_audiodev",
            type=str,
            default=None,
            help="Enables audiodev inside vm",
        )
        group_target.add_argument(
            "-rems",
            "--enable_monitor_socket",
            type=str,
            default=None,
            help="Enables monitor on socket",
        )
        group_target.add_argument(
            "-rn",
            "--vmname",
            type=str,
            default=None,
            help="Name of the vm",
        )
        group_target.add_argument(
            "-rvg",
            "--vga_type",
            type=str,
            default=None,
            help="Tyype of the vga adapter",
        )
        # group_target.add_argument(
        #     "-rce",
        #     "--ci_enabled",
        #     type=str,
        #     default=None,
        #     help="Enable Cloudinit",
        # )
        group_target.add_argument(
            "-rsp",
            "--spice_port",
            type=int,
            default=None,
            help="Port for spice connection",
        )
        group_target.add_argument(
            "-rgrs",
            "--generate_run_script",
            type=bool,
            default=None,
            help="Create run_script",
        )
        group_target.add_argument(
            "-rv",
            "--verbosity",
            type=int,
            default=None,
            help="Name of the vm (0=error,1=warn,2=info,3=debug)",
        )
        group_target.add_argument(
            "-rbu",
            "--build_user",
            type=str,
            default=None,
            help="The utilized user",
        )
        group_target.add_argument(
            "-rbh",
            "--build_homedir",
            type=str,
            default=None,
            help="The homefolder to use",
        )
        group_target.add_argument(
            "-rD",
            "--daemonize",
            type=str,
            default=None,
            help="Non-blocking call to qemu-kvm via Popen (true or false)",
        )
        group_target.add_argument(
            "-rbU",
            "--uefi_boot",
            type=str,
            default=None,
            help="Use uefi boot to run the iso (true or false)",
        )
        group_target.add_argument(
            "-rbS",
            "--secure_boot",
            type=str,
            default=None,
            help="Enable Secureboot",
        )
        group_target.add_argument(
            "-rbC",
            "--cdrom_boot",
            type=str,
            default=None,
            help="Use cdrom to boot vm (true or false)",
        )
        group_target.add_argument(
            "-rbCv",
            "--cdrom_boot_vanilla",
            type=bool,
            default=None,
            help="Use vanilla cdrom path to boot vm",
        )
        group_target.add_argument(
            "-rV",
            "--uefi_ovmf_vars",
            type=str,
            default=None,
            help="Use custom path to omvf vars section",
        )
        group_target.add_argument(
            "-rC",
            "--uefi_ovmf_code",
            type=str,
            default=None,
            help="Use custom path to omvf code section",
        )
        group_target.add_argument(
            "-rc",
            "--res_cpu",
            type=int,
            default=None,
            help="Use custom cpu amount",
        )
        group_target.add_argument(
            "-rm",
            "--res_mem",
            type=int,
            default=None,
            help="Use custom memory amount",
        )
        group_target.add_argument(
            "-rdn",
            "--disks",
            type=str,
            default=None,
            help="List of disks",
        )
        group_target.add_argument(
            "-rnP",
            "--net_ports",
            type=list,
            default=None,
            help="Use custom port forwardings",
        )
        group_target.add_argument(
            "-rnD",
            "--net_devs",
            type=list,
            default=None,
            help="Use custom network devices",
        )
        group_target.add_argument(
            "-rnB",
            "--net_bridges",
            type=list,
            default=None,
            help="Use custom network bridges",
        )
        group_target.add_argument(
            "-rnpf",
            "--net_prepare_fw",
            type=str,
            default=None,
            help="Setup firewall before running vm",
        )
        group_target.add_argument(
            "-rnpn",
            "--net_prepare_nics",
            type=str,
            default=None,
            help="Setup nics before running vm",
        )
        group_target.add_argument(
            "-rnpb",
            "--net_prepare_bridges",
            type=str,
            default=None,
            help="Setup bridges before running vm",
        )
        group_target.add_argument(
            "-rov",
            "--clean_old_vm",
            type=str,
            default=None,
            help="Clean old vm before running a new one",
        )
        return group_target

    def _create_parser_args_env(self, p: argparse.ArgumentParser):
        group_target = p.add_argument_group(
            "TargetArgs",
            description="Defines the target to build or run",
        )
        group_target.add_argument(
            "-ea",
            "--env_args",
            type=str,
            default=None,
            help="Environment variables",
        )
        return group_target

    def _create_parser_args_target(self, p: argparse.ArgumentParser):
        group_target = p.add_argument_group(
            "TargetArgs",
            description="Defines the target to build or run",
        )
        group_target.add_argument(
            "-tf",
            "--file_prefix",
            type=str,
            default=None,
            help="Prefix for output file",
        )
        group_target.add_argument(
            "-te",
            "--file_extension",
            type=str,
            default=None,
            help="Extension for output file",
        )
        group_target.add_argument(
            "-tm",
            "--file_mbr",
            type=str,
            default=None,
            help="path to mbr file",
        )
        group_target.add_argument(
            "-tt",
            "--template",
            type=str,
            default=None,
            help="Template name",
        )
        group_target.add_argument(
            "-to",
            "--template_overlay",
            type=str,
            default=None,
            help="Overlay name",
        )
        group_target.add_argument(
            "-tp",
            "--proctype",
            type=str,
            default=None,
            help="The processor type (run, extract, addons, irmod, iso, all)",
        )
        group_target.add_argument(
            "-tw",
            "--work_path",
            type=str,
            default=None,
            help="The work_path to user",
        )
        return group_target

    def read_cli_group(self, name: str) -> Optional[Any]:
        p = self._create_cli_parser_group(name)
        args = p.parse_known_args()
        kwargs = args[0]._get_kwargs()
        all = {}
        for item in kwargs:
            all[item[0]] = item[1]
        if name == "run":
            return RunArgs(**all)
        elif name == "env":
            return EnvironmentArgs(**all)
        elif name == "target":
            return TargetArgs(**all)
        elif name == "addon_grub":
            return AddonArgsGrub(**all)
        elif name == "addon_ssh":
            return AddonArgsSsh(**all)
        elif name == "addon_answerfile":
            return AddonArgsAnswerFile(**all)
        elif name == "addon_user":
            return AddonArgsUser(**all)
        elif name == "addon_cmd":
            return AddonArgsCmd(**all)
        elif name == "addon_postinstall":
            return AddonArgsPostinstall(**all)
        elif name == "addon_cloudinit":
            return AddonArgsCloudInit(**all)
        elif name == "addon_live":
            return AddonArgsLiveBoot(**all)
        return None
