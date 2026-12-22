from pathlib import Path
import json

ROOT = Path("transientspirit")


def replace_once(path: Path, old: str, new: str) -> None:
    content = path.read_text(encoding="utf-8")
    count = content.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one match in {path}, found {count}")
    path.write_text(content.replace(old, new), encoding="utf-8")


# Spectator mode provides vanilla noclip and excludes the player from the
# standard entity-targeting checks. GhostManager.end restores the saved mode.
ghost_manager = ROOT / "src/main/java/com/transientspirit/ghost/GhostManager.java"
replace_once(
    ghost_manager,
    "        p.setGameMode(GameType.ADVENTURE);\n",
    "        // Vanilla spectator mode provides noclip and excludes this player from\n"
    "        // standard entity targeting. Extra mixins cover modded AI paths.\n"
    "        p.setGameMode(GameType.SPECTATOR);\n",
)
replace_once(
    ghost_manager,
    "        if (p.gameMode.getGameModeForPlayer() != GameType.ADVENTURE\n"
    "                || !p.getAbilities().flying || !p.getAbilities().mayfly) apply(p);\n",
    "        if (p.gameMode.getGameModeForPlayer() != GameType.SPECTATOR\n"
    "                || !p.getAbilities().flying || !p.getAbilities().mayfly) apply(p);\n",
)

mob_mixin = ROOT / "src/main/java/com/transientspirit/mixin/MobMixin.java"
mob_mixin.write_text('''package com.transientspirit.mixin;

import com.transientspirit.ghost.GhostUtil;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Mob;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(Mob.class)
public abstract class MobMixin {
    @Inject(method = "getTarget", at = @At("RETURN"), cancellable = true)
    private void transientspirit$hideTarget(CallbackInfoReturnable<LivingEntity> cir) {
        if (GhostUtil.isGhost(cir.getReturnValue())) cir.setReturnValue(null);
    }

    // Covers vanilla and modded mobs that assign targets through Mob#setTarget.
    @Inject(method = "setTarget", at = @At("HEAD"), cancellable = true)
    private void transientspirit$rejectGhostTarget(LivingEntity target, CallbackInfo ci) {
        if (GhostUtil.isGhost(target)) ci.cancel();
    }
}
''', encoding="utf-8")

targeting_mixin = ROOT / "src/main/java/com/transientspirit/mixin/TargetingConditionsMixin.java"
targeting_mixin.write_text('''package com.transientspirit.mixin;

import com.transientspirit.ghost.GhostUtil;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.targeting.TargetingConditions;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** Reject ghost players in Minecraft's shared entity-targeting predicate. */
@Mixin(TargetingConditions.class)
public abstract class TargetingConditionsMixin {
    @Inject(method = "test", at = @At("HEAD"), cancellable = true)
    private void transientspirit$ignoreGhost(LivingEntity baseEntity, LivingEntity targetEntity,
                                             CallbackInfoReturnable<Boolean> cir) {
        if (GhostUtil.isGhost(targetEntity)) cir.setReturnValue(false);
    }
}
''', encoding="utf-8")

mixins_path = ROOT / "src/main/resources/transientspirit.mixins.json"
mixins = json.loads(mixins_path.read_text(encoding="utf-8"))
if "TargetingConditionsMixin" not in mixins["mixins"]:
    mixins["mixins"].append("TargetingConditionsMixin")
mixins_path.write_text(json.dumps(mixins, indent=2) + "\n", encoding="utf-8")

print("Applied spectator-style noclip and cross-mod entity-targeting protections.")
