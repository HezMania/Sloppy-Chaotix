param([string]$SonLVLApiPath='F:\SonLVL\SonLVLAPI.dll')
$ErrorActionPreference='Stop'
$project=Split-Path -Parent $PSScriptRoot
Add-Type -Path $SonLVLApiPath
$formatAssembly=Join-Path $project "TEMPfolder/sonlvl-format-roundtrip-$PID.dll"
Add-Type -ReferencedAssemblies @($SonLVLApiPath,'System.Drawing') -Path (Join-Path $project 'SonLVL INI Files/Engine/Formats.cs') -OutputAssembly $formatAssembly
Add-Type -Path $formatAssembly
Add-Type -ReferencedAssemblies @($SonLVLApiPath,'System.Drawing', [SonicEngine.SonLVL.EngineObjects].Assembly.Location) -TypeDefinition @'
using System;
using System.Collections.Generic;
using System.IO;
using SonicRetro.SonLVL.API;
using SonicEngine.SonLVL;
public static class EditorRoundTripVerifier
{
    static void Equal(byte[] a, byte[] b, string name) {
        if(a.Length!=b.Length)throw new Exception("Length changed: "+name);
        for(int i=0;i<a.Length;i++)if(a[i]!=b[i])throw new Exception("Byte changed at "+i+": "+name);
    }
    public static int Objects(string path) {
        byte[] source=File.ReadAllBytes(path);EngineObjects format=new EngineObjects();bool end;
        List<ObjectEntry> objects=format.ReadLayout(source,out end);Equal(source,format.WriteLayout(objects,end),path);
        int record=0;
        foreach(ObjectEntry entry in objects) {
            int rawY=(source[record+2]<<8)|source[record+3];
            if(entry.Y!=(rawY&0x1FFF) || entry.XFlip!=((rawY&0x4000)!=0) || entry.YFlip!=((rawY&0x8000)!=0))throw new Exception("Position/flip decode differs: "+path);
            byte[] raw=entry.GetBytes();EngineObjectEntry copy=new EngineObjectEntry();copy.FromBytes(raw);
            ushort oldY=entry.Y;entry.Y=0x1ABC;byte[] edited=entry.GetBytes();entry.Y=oldY;
            if((((edited[2]<<8)|edited[3])&0x1FFF)!=0x1ABC || (edited[2]&0xE0)!=(raw[2]&0xE0) || edited[4]!=raw[4] || edited[5]!=raw[5])throw new Exception("Object edit changed flags or subtype: "+path);
            record+=6;
        }
        return objects.Count;
    }
    public static int Layout(string path) {
        byte[] source=File.ReadAllBytes(path),saved;EngineLayout format=new EngineLayout();LayoutData layout=new LayoutData();
        format.ReadLayout(source,layout);format.WriteLayout(layout,out saved);Equal(source,saved,path);
        ushort old=layout.FGLayout[0,0];layout.FGLayout[0,0]=(ushort)(old^1);format.WriteLayout(layout,out saved);
        LayoutData reread=new LayoutData();new EngineLayout().ReadLayout(saved,reread);
        for(int y=0;y<layout.FGLayout.GetLength(1);y++)for(int x=0;x<layout.FGLayout.GetLength(0);x++)if(layout.FGLayout[x,y]!=reread.FGLayout[x,y])throw new Exception("Lost FG edit: "+path);
        for(int y=0;y<layout.BGLayout.GetLength(1);y++)for(int x=0;x<layout.BGLayout.GetLength(0);x++)if(layout.BGLayout[x,y]!=reread.BGLayout[x,y])throw new Exception("BG changed after FG edit: "+path);
        return layout.FGLayout.GetLength(1);
    }
    public static void Boundaries() {
        foreach(int y in new int[]{0,4095,4096,4351,8191})for(int flags=0;flags<8;flags++) {
            int rawY=y|(flags<<13);byte[] raw={0x12,0x34,(byte)(rawY>>8),(byte)rawY,0xA5,0xF7};
            EngineObjectEntry entry=new EngineObjectEntry();entry.FromBytes(raw);
            if(entry.Y!=y)throw new Exception("13-bit boundary decode failed");Equal(raw,entry.GetBytes(),"Y boundary");
        }
        // Two FG rows and the BG deliberately share a row in a packed layout.
        byte[] shared=new byte[138];shared[1]=2;shared[3]=2;shared[5]=2;shared[7]=1;
        foreach(int at in new int[]{8,10,12}){shared[at]=0x80;shared[at+1]=136;}shared[136]=3;shared[137]=4;
        EngineLayout format=new EngineLayout();LayoutData layout=new LayoutData();format.ReadLayout(shared,layout);
        layout.FGLayout[0,0]=5;byte[] saved;format.WriteLayout(layout,out saved);LayoutData reread=new LayoutData();new EngineLayout().ReadLayout(saved,reread);
        if(reread.FGLayout[0,0]!=5 || reread.FGLayout[0,1]!=3 || reread.BGLayout[0,0]!=3)throw new Exception("Aliased layout row edit lost data");
    }
}
'@
[EditorRoundTripVerifier]::Boundaries()
$objects=@();$layouts=@()
foreach($profile in @('SonLVL.ini','SonLVL.rev00.ini')) {
 $text=Get-Content (Join-Path $project "SonLVL INI Files/$profile") -Raw
 $objects+=@([regex]::Matches($text,'(?m)^objects=([^\r\n]+)')|ForEach-Object {$_.Groups[1].Value})
 $layouts+=@([regex]::Matches($text,'(?m)^layout=([^\r\n]+)')|ForEach-Object {$_.Groups[1].Value})
}
$records=0;$maxHeight=0
foreach($path in @($objects|Sort-Object -Unique)) {$full=[IO.Path]::GetFullPath((Join-Path (Join-Path $project 'SonLVL INI Files') $path));$records+=[EditorRoundTripVerifier]::Objects($full)}
foreach($path in @($layouts|Sort-Object -Unique)) {$full=[IO.Path]::GetFullPath((Join-Path (Join-Path $project 'SonLVL INI Files') $path));$height=[EditorRoundTripVerifier]::Layout($full);$maxHeight=[Math]::Max($height,$maxHeight)}
$report=[pscustomobject]@{status='PASS';objectFiles=@($objects|Sort-Object -Unique).Count;placementRecords=$records;layoutFiles=@($layouts|Sort-Object -Unique).Count;maximumForegroundHeight=$maxHeight;unchangedSavesByteExact=$true;editedY13BitsPreserveFlags=$true;foregroundEditsPreserveBackground=$true;sharedRowEditsPreserveOtherRows=$true;runtimeFilesWritten=$false}
$report|ConvertTo-Json|Set-Content (Join-Path $project '32x/generated/sonlvl-roundtrip.json')
$report|ConvertTo-Json
