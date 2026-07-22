# bot.py
# [Dikerjakan Orang B] Logika event Discord dan Slash Commands
import discord
from discord import app_commands
from discord.ext import commands

import database

STATUS_EMOJI = {"Pending": "⏳", "In Progress": "🔧", "Done": "✅"}

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    database.init_db()
    await bot.tree.sync()
    print(f"Bot login sebagai {bot.user}")


@bot.tree.command(name="start", description="Mulai menggunakan bot manajemen tugas")
async def start(interaction: discord.Interaction):
    await interaction.response.send_message(
        "👋 Halo! Aku bot manajemen tugas kelompok.\n"
        "Gunakan `/help` untuk melihat semua perintah."
    )


@bot.tree.command(name="help", description="Lihat daftar perintah bot")
async def help_command(interaction: discord.Interaction):
    embed = discord.Embed(title="📋 Perintah Bot Tugas", color=discord.Color.blue())
    embed.add_field(name="/tambah [nama] [deadline]", value="Simpan tugas baru", inline=False)
    embed.add_field(name="/list", value="Tampilkan semua tugas aktif", inline=False)
    embed.add_field(name="/proses [id]", value="Tandai tugas sedang dikerjakan", inline=False)
    embed.add_field(name="/selesai [id]", value="Tandai tugas selesai", inline=False)
    embed.add_field(name="/hapus [id]", value="Hapus tugas", inline=False)
    await interaction.response.send_message(embed=embed)


@bot.tree.command(name="tambah", description="Tambah tugas baru")
@app_commands.describe(nama="Nama tugas", deadline="Deadline, misal 29/07/2026")
async def tambah(interaction: discord.Interaction, nama: str, deadline: str):
    id_tugas = database.tambah_tugas(
        nama, deadline, interaction.user.display_name, interaction.guild_id
    )
    await interaction.response.send_message(
        f"✅ Tugas **#{id_tugas} {nama}** ditambahkan (deadline: {deadline})."
    )


@bot.tree.command(name="list", description="Lihat semua tugas aktif")
async def list_command(interaction: discord.Interaction):
    tugas = database.list_tugas(interaction.guild_id)
    if not tugas:
        await interaction.response.send_message("🎉 Tidak ada tugas aktif!")
        return
    embed = discord.Embed(title="📌 Daftar Tugas", color=discord.Color.green())
    for id_t, nama, deadline, status, pembuat in tugas:
        emoji = STATUS_EMOJI.get(status, "")
        embed.add_field(
            name=f"#{id_t} {nama}",
            value=f"{emoji} {status} | Deadline: {deadline} | Oleh: {pembuat}",
            inline=False,
        )
    await interaction.response.send_message(embed=embed)


@bot.tree.command(name="proses", description="Tandai tugas sedang dikerjakan")
@app_commands.describe(id_tugas="ID tugas")
async def proses(interaction: discord.Interaction, id_tugas: int):
    if database.ubah_status(id_tugas, "In Progress"):
        await interaction.response.send_message(f"🔧 Tugas #{id_tugas} sedang dikerjakan!")
    else:
        await interaction.response.send_message(f"❌ Tugas #{id_tugas} tidak ditemukan.")


@bot.tree.command(name="selesai", description="Tandai tugas selesai")
@app_commands.describe(id_tugas="ID tugas")
async def selesai(interaction: discord.Interaction, id_tugas: int):
    if database.ubah_status(id_tugas, "Done"):
        await interaction.response.send_message(f"✅ Tugas #{id_tugas} selesai! Kerja bagus!")
    else:
        await interaction.response.send_message(f"❌ Tugas #{id_tugas} tidak ditemukan.")


@bot.tree.command(name="hapus", description="Hapus tugas")
@app_commands.describe(id_tugas="ID tugas")
async def hapus(interaction: discord.Interaction, id_tugas: int):
    if database.hapus_tugas(id_tugas):
        await interaction.response.send_message(f"🗑️ Tugas #{id_tugas} dihapus.")
    else:
        await interaction.response.send_message(f"❌ Tugas #{id_tugas} tidak ditemukan.")
