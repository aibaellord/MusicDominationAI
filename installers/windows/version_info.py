"""
Windows Version Information
Version information for Windows executable.
"""

VSVersionInfo(
    ffi=FixedFileInfo(
        filevers=(1, 0, 0, 0),
        prodvers=(1, 0, 0, 0),
        mask=0x3f,
        flags=0x0,
        OS=0x40004,
        fileType=0x1,
        subtype=0x0,
        date=(0, 0)
    ),
    kids=[
        StringFileInfo(
            [
                StringTable(
                    u'040904B0',
                    [
                        StringStruct(u'CompanyName', u'Ultimate System'),
                        StringStruct(u'FileDescription', u'Ultimate System Desktop Application'),
                        StringStruct(u'FileVersion', u'1.0.0.0'),
                        StringStruct(u'InternalName', u'UltimateSystem'),
                        StringStruct(u'LegalCopyright', u'Copyright © 2024 Ultimate System. All rights reserved.'),
                        StringStruct(u'OriginalFilename', u'UltimateSystem.exe'),
                        StringStruct(u'ProductName', u'Ultimate System'),
                        StringStruct(u'ProductVersion', u'1.0.0.0')
                    ]
                )
            ]
        ),
        VarFileInfo([VarStruct(u'Translation', [1033, 1200])])
    ]
)

