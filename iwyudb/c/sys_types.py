#! /usr/bin/env python3
#


__all__ = [
    "HEADER_2_SYMBOLS",
]


HEADER_2_SYMBOLS = {
    "sys/types.h": [
        # https://pubs.opengroup.org/onlinepubs/007908799/xsh/systypes.h.html
        "blkcnt_t",
        "blksize_t",
        "clock_t",
        "clockid_t",
        "dev_t",
        "fsblkcnt_t",
        "fsfilcnt_t",
        "gid_t",
        # "id_t",
        "ino_t",
        "key_t",
        "mode_t",
        "nlink_t",
        "off_t",
        "pid_t",
        "pthread_attr_t",
        "pthread_cond_t",
        "pthread_condattr_t",
        "pthread_key_t",
        "pthread_mutex_t",
        "pthread_mutexattr_t",
        "pthread_once_t",
        "pthread_rwlock_t",
        "pthread_rwlockattr_t",
        "pthread_t",
        # "size_t",
        "ssize_t",
        "suseconds_t",
        "time_t",
        "timer_t",
        "uid_t",
        "useconds_t",
    ],
}
