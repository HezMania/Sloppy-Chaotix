using System;
using System.Collections.Generic;
using System.Drawing;
using System.IO;
using SonicRetro.SonLVL.API;

namespace SonicEngine.SonLVL
{
    // The game uses the S1 six-byte placement record with a 13-bit Y position.
    public class EngineObjectEntry : SonicRetro.SonLVL.API.S1.S1ObjectEntry
    {
        private byte reserved;
        public override void FromBytes(byte[] data)
        {
            base.FromBytes(data);
            Y = (ushort)(((data[2] << 8) | data[3]) & 0x1FFF);
            reserved = (byte)(data[2] & 0x20);
        }
        public override byte[] GetBytes()
        {
            if (Y > 0x1FFF) throw new InvalidDataException("Sonic Engine object Y exceeds 8191.");
            byte[] data = base.GetBytes();
            data[2] = (byte)((data[2] & 0xC0) | reserved | (Y >> 8));
            data[3] = (byte)Y;
            return data;
        }
    }

    public class EngineObjects : ObjectLayoutFormat
    {
        private byte[] tail = { 255, 255, 0, 0, 0, 0 };
        public override Type ObjectType { get { return typeof(EngineObjectEntry); } }
        public override CompressionType DefaultCompression { get { return CompressionType.Uncompressed; } }
        public override List<ObjectEntry> ReadLayout(byte[] data, out bool terminator)
        {
            List<ObjectEntry> result = new List<ObjectEntry>();
            int at = 0;
            while (at + 1 < data.Length && !(data[at] == 255 && data[at + 1] == 255))
            {
                if (at + 6 > data.Length) throw new InvalidDataException("Truncated object record.");
                byte[] record = new byte[6]; Array.Copy(data, at, record, 0, 6);
                EngineObjectEntry entry = new EngineObjectEntry(); entry.FromBytes(record);
                result.Add(entry); at += 6;
            }
            terminator = at + 1 < data.Length;
            tail = new byte[data.Length - at]; Array.Copy(data, at, tail, 0, tail.Length);
            return result;
        }
        public override byte[] WriteLayout(List<ObjectEntry> objects, bool terminator)
        {
            using (MemoryStream stream = new MemoryStream())
            {
                foreach (ObjectEntry entry in objects) { byte[] data = entry.GetBytes(); stream.Write(data, 0, data.Length); }
                if (terminator) { byte[] end = tail.Length >= 2 ? tail : new byte[] { 255, 255, 0, 0, 0, 0 }; stream.Write(end, 0, end.Length); }
                return stream.ToArray();
            }
        }
    }

    // Layouts retain the game's row pointers, including extended row tables and
    // padding. An unchanged editor save must not repack or truncate runtime data.
    public class EngineLayout : LayoutFormatCombined
    {
        private byte[] original;
        private static int Word(byte[] data, int at) { return (data[at] << 8) | data[at + 1]; }
        private static void Put(byte[] data, int at, int value) { data[at] = (byte)(value >> 8); data[at + 1] = (byte)value; }
        public override CompressionType DefaultCompression { get { return CompressionType.Uncompressed; } }
        public override bool IsResizable { get { return true; } }
        public override Size MaxSize { get { return new Size(256, 64); } }
        public override Size DefaultSize { get { return new Size(64, 16); } }
        public override int MaxBytes { get { return 4096; } }
        public override void ReadLayout(byte[] data, LayoutData layout)
        {
            if (data.Length < 8) throw new InvalidDataException("Missing Sonic Engine layout header.");
            int fw = Word(data, 0), bw = Word(data, 2), fh = Word(data, 4), bh = Word(data, 6);
            if (Math.Min(Math.Min(fw, bw), Math.Min(fh, bh)) < 1 || Math.Max(fw, bw) > 256 || Math.Max(fh, bh) > 64)
                throw new InvalidDataException("Invalid Sonic Engine layout dimensions.");
            original = (byte[])data.Clone();
            layout.FGLayout = ReadPlane(data, fw, fh, 8);
            layout.BGLayout = ReadPlane(data, bw, bh, 10);
        }
        private static ushort[,] ReadPlane(byte[] data, int width, int height, int table)
        {
            ushort[,] result = new ushort[width, height];
            for (int y = 0; y < height; y++)
            {
                if (table + y * 4 + 2 > data.Length) throw new InvalidDataException("Truncated layout row table.");
                int row = Word(data, table + y * 4) - 0x8000;
                if (row < 0 || row + width > data.Length) throw new InvalidDataException("Layout row pointer outside the file.");
                for (int x = 0; x < width; x++) result[x, y] = data[row + x];
            }
            return result;
        }
        public override void WriteLayout(LayoutData layout, out byte[] data)
        {
            int fw = layout.FGLayout.GetLength(0), fh = layout.FGLayout.GetLength(1);
            int bw = layout.BGLayout.GetLength(0), bh = layout.BGLayout.GetLength(1);
            if (fw < 1 || bw < 1 || fh < 1 || bh < 1 || Math.Max(fw, bw) > 256 || Math.Max(fh, bh) > 64)
                throw new InvalidDataException("Layout exceeds the engine's 256 by 64 chunk limit.");
            if (original != null && Word(original, 0) == fw && Word(original, 2) == bw && Word(original, 4) == fh && Word(original, 6) == bh && CanKeepPointers(original, layout))
                data = (byte[])original.Clone();
            else
            {
                int rows = Math.Max(32, Math.Max(fh, bh)), start = 8 + rows * 4;
                int size = start + fw * fh + bw * bh;
                if (size > MaxBytes) throw new InvalidDataException("Layout exceeds the engine's 4096-byte layout buffer.");
                data = new byte[size]; Put(data, 0, fw); Put(data, 2, bw); Put(data, 4, fh); Put(data, 6, bh);
                for (int y = 0; y < fh; y++) Put(data, 8 + y * 4, 0x8000 + start + y * fw);
                for (int y = 0; y < bh; y++) Put(data, 10 + y * 4, 0x8000 + start + fw * fh + y * bw);
            }
            WritePlane(data, layout.FGLayout, 8); WritePlane(data, layout.BGLayout, 10);
        }
        private static bool CanKeepPointers(byte[] data, LayoutData layout)
        {
            Dictionary<int, ushort> values = new Dictionary<int, ushort>();
            ushort[][,] planes = { layout.FGLayout, layout.BGLayout };
            for (int p = 0; p < 2; p++) for (int y = 0; y < planes[p].GetLength(1); y++)
            {
                int row = Word(data, 8 + p * 2 + y * 4) - 0x8000;
                for (int x = 0; x < planes[p].GetLength(0); x++)
                {
                    ushort previous;
                    if (values.TryGetValue(row + x, out previous) && previous != planes[p][x, y]) return false;
                    values[row + x] = planes[p][x, y];
                }
            }
            return true;
        }
        private static void WritePlane(byte[] data, ushort[,] plane, int table)
        {
            for (int y = 0; y < plane.GetLength(1); y++)
            {
                int row = Word(data, table + y * 4) - 0x8000;
                for (int x = 0; x < plane.GetLength(0); x++)
                {
                    if (plane[x, y] > 255) throw new InvalidDataException("Chunk IDs must fit in one byte.");
                    data[row + x] = (byte)plane[x, y];
                }
            }
        }
    }
}
