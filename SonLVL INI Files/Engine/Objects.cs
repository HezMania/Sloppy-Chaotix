using System;
using System.Collections.Generic;
using System.Collections.ObjectModel;
using System.Drawing;
using System.IO;
using SonicRetro.SonLVL.API;

namespace SonicEngine.SonLVL
{
    // Editor-only RGB555 previews. SonLVL's indexed Sprite API requires a
    // nearest-color display conversion; source previews keep original colors.
    // This never changes a game palette, sprite bank or placement record.
    public class RenderedObject : ObjectDefinition
    {
        protected ObjectData data;
        protected Dictionary<byte, string> files = new Dictionary<byte, string>();
        protected Dictionary<byte, string> names = new Dictionary<byte, string>();
        private static readonly Dictionary<string, Sprite> cache = new Dictionary<string, Sprite>();
        private ReadOnlyCollection<byte> subtypes;
        public override void Init(ObjectData value)
        {
            data = value;
            foreach (KeyValuePair<string, string> property in value.CustomProperties)
            {
                byte subtype;
                if (property.Key.StartsWith("preview") && property.Key.Length == 9 && Byte.TryParse(property.Key.Substring(7), System.Globalization.NumberStyles.HexNumber, null, out subtype))
                    files[subtype] = property.Value;
                if (property.Key.StartsWith("label") && property.Key.Length == 7 && Byte.TryParse(property.Key.Substring(5), System.Globalization.NumberStyles.HexNumber, null, out subtype))
                    names[subtype] = property.Value;
            }
            List<byte> keys = new List<byte>(files.Keys); keys.Sort(); subtypes = new ReadOnlyCollection<byte>(keys);
            if (String.IsNullOrEmpty(data.Image) || !File.Exists(data.Image)) throw new FileNotFoundException("Missing editor preview", data.Image);
            foreach (string file in files.Values) if (!File.Exists(file)) throw new FileNotFoundException("Missing subtype preview", file);
        }
        public override string Name { get { return data.Name; } }
        public override bool RememberState { get { return data.RememberState; } }
        public override byte DefaultSubtype { get { return data.DefaultSubtype; } }
        public override bool Debug { get { return data.Debug; } }
        public override ReadOnlyCollection<byte> Subtypes { get { return subtypes; } }
        public override string SubtypeName(byte subtype) { string value; return names.TryGetValue(subtype, out value) ? value : "Parameter $" + subtype.ToString("X2"); }
        public override Sprite Image { get { return Preview(data.Image); } }
        public override Sprite SubtypeImage(byte subtype) { string file; return Preview(files.TryGetValue(subtype, out file) ? file : data.Image); }
        public override Sprite GetSprite(ObjectEntry obj) { return new Sprite(SubtypeImage(obj.SubType), obj.XFlip, obj.YFlip); }

        protected static Sprite Preview(string filename)
        {
            Color[] palette = new Color[64]; string key = Path.GetFullPath(filename) + ":" + File.GetLastWriteTimeUtc(filename).Ticks;
            for (int n = 0; n < 64; n++) { palette[n] = LevelData.PaletteToColor(n >> 4, n & 15, false); key += ":" + palette[n].ToArgb().ToString("X8"); }
            lock (cache)
            {
                Sprite result;
                if (cache.TryGetValue(key, out result)) return result;
                using (BinaryReader reader = new BinaryReader(File.OpenRead(filename)))
                {
                    int x = reader.ReadInt16(), y = reader.ReadInt16(), width = reader.ReadUInt16(), height = reader.ReadUInt16();
                    BitmapBits bitmap = new BitmapBits(width, height); Dictionary<ushort, byte> colors = new Dictionary<ushort, byte>();
                    for (int n = 0; n < width * height; n++)
                    {
                        ushort color = reader.ReadUInt16(); if (color == 0) continue;
                        byte index;
                        if (!colors.TryGetValue(color, out index))
                        {
                            int r = (color & 31) * 255 / 31, g = ((color >> 5) & 31) * 255 / 31, b = ((color >> 10) & 31) * 255 / 31;
                            int best = Int32.MaxValue; index = 1;
                            for (byte candidate = 1; candidate < 64; candidate++)
                            {
                                int dr = r - palette[candidate].R, dg = g - palette[candidate].G, db = b - palette[candidate].B;
                                int error = dr * dr + dg * dg + db * db;
                                if (error < best) { best = error; index = candidate; }
                            }
                            colors[color] = index;
                        }
                        bitmap.Bits[n] = index;
                    }
                    result = new Sprite(bitmap, x, y); cache[key] = result; return result;
                }
            }
        }

        public override PropertySpec[] CustomProperties
        {
            get { return new PropertySpec[] {
                new PropertySpec("Parameter low nibble", typeof(int), "Object parameters", "Low four subtype bits; preserves the high bits.", 0,
                    o => o.SubType & 15, (o, v) => o.SubType = (byte)((o.SubType & 240) | (Convert.ToInt32(v) & 15))),
                new PropertySpec("Parameter high nibble", typeof(int), "Object parameters", "High four subtype bits; preserves the low bits.", 0,
                    o => o.SubType >> 4, (o, v) => o.SubType = (byte)((o.SubType & 15) | ((Convert.ToInt32(v) & 15) << 4))) }; }
        }
    }

    public class Ring : RenderedObject
    {
        private static readonly int[,] spacing = { {16,0},{24,0},{32,0},{0,16},{0,24},{0,32},{16,16},{24,24},{32,32},{-16,16},{-24,24},{-32,32},{16,8},{24,16},{-16,8},{-24,16} };
        public override Sprite GetSprite(ObjectEntry obj)
        {
            List<Sprite> sprites = new List<Sprite>(); int pattern = obj.SubType >> 4;
            for (int i = 0; i < Math.Min(6, obj.SubType & 7) + 1; i++) sprites.Add(new Sprite(Image, i * spacing[pattern, 0], i * spacing[pattern, 1]));
            return new Sprite(sprites);
        }
        public override PropertySpec[] CustomProperties { get { return new PropertySpec[] {
            new PropertySpec("Count", typeof(int), "Ring formation", "Number of rings (1 to 7).", 1,
                o => Math.Min(6, o.SubType & 7) + 1, (o, v) => o.SubType = (byte)((o.SubType & 248) | (Math.Max(1, Math.Min(7, Convert.ToInt32(v))) - 1))),
            new PropertySpec("Direction", typeof(int), "Ring formation", "Spacing pattern (0 to 15), matching the engine's ring spacing table.", 0,
                o => o.SubType >> 4, (o, v) => o.SubType = (byte)((o.SubType & 15) | ((Convert.ToInt32(v) & 15) << 4))) }; } }
    }

    public class RingFormation : RenderedObject
    {
        public override Sprite GetSprite(ObjectEntry obj)
        {
            int bank = data.CustomProperties.ContainsKey("formationbank") ? Int32.Parse(data.CustomProperties["formationbank"]) : 0;
            byte[] offsets = File.ReadAllBytes("../artunc/BBZ Scenery/Ring Offsets.bin");
            int start = ((obj.SubType & 15) + bank) * 16, mask = obj.SubType >> 4;
            List<Sprite> sprites = new List<Sprite>();
            for (int i = 0; i < 4; i++) if ((mask & (1 << i)) != 0)
            {
                int x = (short)((offsets[start + i * 4] << 8) | offsets[start + i * 4 + 1]);
                int y = (short)((offsets[start + i * 4 + 2] << 8) | offsets[start + i * 4 + 3]);
                sprites.Add(new Sprite(Image, x, y));
            }
            return sprites.Count == 0 ? Image : new Sprite(sprites);
        }
    }
}

// Generated per-definition cache types.
namespace SonicEngine.SonLVL
{
    public class Editor_AA_spring_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Animated_solid_assembly_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Capture_transporter_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Catapult_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Collapsing_bridge_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Decoration_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Decorative_ring_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Ground_robot_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Palette_wheel_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Patrol_robot_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Power_generator_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Priority_region_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Roaming_robot_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Route_elevator_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Swing_arm_robot_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Tall_telescoping_gate_f8ef71f589 : RenderedObject { }
    public class Editor_Amazing_Arena_Telescoping_gate_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Bee_enemy_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Boxing_robot_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Bumper_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Collapsing_platform_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Fading_wall_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Floor_switch_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Flower_machine_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Level_exit_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Linked_shutter_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Pincer_enemy_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Remote_door_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Ring_gate_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Route_marker_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Shrinking_gate_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Spider_enemy_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Spiked_botanical_ball_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Stage_controller_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Tall_linked_door_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Transport_lift_f8ef71f589 : RenderedObject { }
    public class Editor_Botanic_Base_Wall_switch_f8ef71f589 : RenderedObject { }
    public class Editor_CTTZ_spring_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Articulated_turret_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Assist_launcher_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Collapsing_bridge_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Conveyor_direction_switch_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Double_launch_platform_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Final_stage_launch_device_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Guided_launch_platform_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Left_proximity_shutter_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Patrol_shooter_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Priority_arch_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Pulsing_solid_platform_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Right_proximity_shutter_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Route_ferry_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Scripted_lift_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Segmented_patrol_enemy_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Sine_flyer_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Switch_bridge_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_Techno_Tower_Transforming_shooter_f8ef71f589 : RenderedObject { }
    public class Editor_Chaotix_ring_formation_patterns_0_15_f8ef71f589 : RingFormation { }
    public class Editor_Chaotix_ring_formation_patterns_16_31_f8ef71f589 : RingFormation { }
    public class Editor_Checkpoint_f8ef71f589 : RenderedObject { }
    public class Editor_Giant_bonus_ring_50_rings_f8ef71f589 : RenderedObject { }
    public class Editor_Island_spring_f8ef71f589 : RenderedObject { }
    public class Editor_Isolated_Island_Breakable_platform_f8ef71f589 : RenderedObject { }
    public class Editor_Isolated_Island_Elevator_pressure_switch_f8ef71f589 : RenderedObject { }
    public class Editor_Isolated_Island_Lead_pressure_switch_f8ef71f589 : RenderedObject { }
    public class Editor_Isolated_Island_Linked_elevator_f8ef71f589 : RenderedObject { }
    public class Editor_Isolated_Island_Linked_shutter_f8ef71f589 : RenderedObject { }
    public class Editor_Isolated_Island_Partner_pressure_switch_f8ef71f589 : RenderedObject { }
    public class Editor_Isolated_Island_Partner_recall_anchor_f8ef71f589 : RenderedObject { }
    public class Editor_Legacy_bonus_ring_placement_bonus_stages_disabled_f8ef71f589 : RenderedObject { }
    public class Editor_MM_spring_f8ef71f589 : RenderedObject { }
    public class Editor_Marina_Madness_Bomb_launching_patrol_robot_f8ef71f589 : RenderedObject { }
    public class Editor_Marina_Madness_Button_gate_f8ef71f589 : RenderedObject { }
    public class Editor_Marina_Madness_Collapsing_bridge_f8ef71f589 : RenderedObject { }
    public class Editor_Marina_Madness_Fast_straight_flyer_f8ef71f589 : RenderedObject { }
    public class Editor_Marina_Madness_Horizontal_swimmer_f8ef71f589 : RenderedObject { }
    public class Editor_Marina_Madness_Hovering_robot_f8ef71f589 : RenderedObject { }
    public class Editor_Marina_Madness_Moving_ship_hull_f8ef71f589 : RenderedObject { }
    public class Editor_Marina_Madness_Persistent_ship_hull_f8ef71f589 : RenderedObject { }
    public class Editor_Marina_Madness_Room_transport_controller_f8ef71f589 : RenderedObject { }
    public class Editor_Marina_Madness_Straight_flyer_f8ef71f589 : RenderedObject { }
    public class Editor_Marina_Madness_Vertical_swimmer_f8ef71f589 : RenderedObject { }
    public class Editor_Monitor_f8ef71f589 : RenderedObject { }
    public class Editor_Ring_f8ef71f589 : Ring { }
    public class Editor_SSZ_spring_f8ef71f589 : RenderedObject { }
    public class Editor_Signpost_32X_face_follows_leader_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Bomb_Dropper_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Collapsing_Bridge_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Controlled_Bridge_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Decoration_Platform_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Falling_Cage_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Hopping_Robot_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Launch_Lever_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Retracting_Column_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Ring_Parasite_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Roaming_Bumper_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Sine_Ferry_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Solid_Block_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Swinging_Rod_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Transport_Lift_f8ef71f589 : RenderedObject { }
    public class Editor_Speed_Slider_Walking_Robot_f8ef71f589 : RenderedObject { }
    public class Editor_Spikes_f8ef71f589 : RenderedObject { }
    public class Editor_Waterfall_sound_emitter_f8ef71f589 : RenderedObject { }
    public class Editor_World_Entrance_aperture_panel_f8ef71f589 : RenderedObject { }
    public class Editor_World_Entrance_original_program_f8ef71f589 : RenderedObject { }
}
