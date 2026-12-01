import { useEffect, useState } from "react";
import { supabase } from "../supabase.js";

export default function ResetPassword() {
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [isRecovery, setIsRecovery] = useState(false);
  const [checkingLink, setCheckingLink] = useState(true);
  const [saving, setSaving] = useState(false);
  const [returningHome, setReturningHome] = useState(false);
  const [error, setError] = useState("");
  const [updated, setUpdated] = useState(false);

  useEffect(() => {
    const recoveryUrl = new URL(window.location.href);
    const hasRecoveryLink =
      recoveryUrl.hash.includes("type=recovery") ||
      recoveryUrl.searchParams.has("code");

    const {
      data: { subscription },
    } = supabase.auth.onAuthStateChange((event) => {
      if (event === "PASSWORD_RECOVERY") {
        setIsRecovery(true);
        setCheckingLink(false);
      }
    });

    if (hasRecoveryLink) {
      supabase.auth.getSession().then(({ data, error: sessionError }) => {
        if (!sessionError && data.session) setIsRecovery(true);
        setCheckingLink(false);
      });
    } else {
      setCheckingLink(false);
    }

    return () => subscription.unsubscribe();
  }, []);

  const handleSubmit = async (event) => {
    event.preventDefault();
    setError("");

    if (password.length < 6) {
      setError("La contraseña debe tener al menos 6 caracteres.");
      return;
    }

    if (password !== confirmPassword) {
      setError("Las contraseñas no coinciden.");
      return;
    }

    setSaving(true);
    let updateError;

    try {
      const result = await supabase.auth.updateUser({ password });
      updateError = result.error;
    } catch (requestError) {
      updateError = requestError;
    } finally {
      setSaving(false);
    }

    if (updateError) {
      console.error("Error al actualizar la contraseña:", updateError);
      const errorCode = updateError.code?.toLowerCase();
      const errorMessage = updateError.message?.toLowerCase() || "";

      if (
        errorCode === "weak_password" ||
        errorMessage.includes("weak password") ||
        errorMessage.includes("password should be at least")
      ) {
        setError(
          "La contraseña no cumple los requisitos de seguridad. Probá con una más larga y que combine letras y números."
        );
      } else if (
        errorCode === "session_not_found" ||
        errorCode === "reauthentication_needed" ||
        updateError.status === 401
      ) {
        setError(
          "El enlace de recuperación venció. Volvé al inicio de sesión y pedí uno nuevo."
        );
      } else {
        setError(
          `No se pudo cambiar la contraseña. Detalle: ${updateError.message || "error de conexión"}`
        );
      }
      return;
    }

    setUpdated(true);
  };

  const handleReturnHome = async () => {
    setReturningHome(true);
    try {
      await supabase.auth.signOut();
    } finally {
      window.location.href = "/";
    }
  };

  return (
    <main className="min-h-screen bg-[#080808] px-4 py-32 text-white">
      <div className="mx-auto w-full max-w-md rounded-2xl border border-white/10 bg-[#111111] p-6 shadow-2xl sm:p-8">
        <h1 className="mb-2 text-3xl font-black">
          {updated
            ? "¡Cambio de contraseña exitoso!"
            : isRecovery
              ? "Cambiar contraseña"
              : "Recuperar contraseña"}
        </h1>

        {checkingLink ? (
          <p className="mt-6 text-gray-400">Verificando el enlace...</p>
        ) : updated ? (
          <div className="mt-6 space-y-5 text-center">
            <div className="mx-auto flex h-16 w-16 items-center justify-center rounded-full bg-green-500/15 text-3xl font-bold text-green-400">
              ✓
            </div>
            <p className="text-gray-300">
              Tu contraseña se actualizó correctamente. Ya podés volver a la página principal.
            </p>
            <button
              type="button"
              onClick={handleReturnHome}
              disabled={returningHome}
              className="w-full rounded-lg bg-[#e71921] py-3 font-bold text-white transition hover:bg-[#ff2a33] disabled:cursor-not-allowed disabled:opacity-50"
            >
              {returningHome ? "Volviendo..." : "Volver al inicio"}
            </button>
          </div>
        ) : !isRecovery ? (
          <div className="mt-6 space-y-5">
            <p className="text-gray-300">
              El enlace no es válido o venció. Volvé al inicio de sesión y pedí uno nuevo.
            </p>
            <a
              href="/login"
              className="block w-full rounded-lg bg-[#e71921] py-3 text-center font-bold text-white transition hover:bg-[#ff2a33]"
            >
              Volver al inicio de sesión
            </a>
          </div>
        ) : (
          <form onSubmit={handleSubmit} className="mt-6 space-y-5">
            <p className="text-gray-400">Elegí una contraseña nueva para tu cuenta.</p>

            <div>
              <label className="mb-2 block text-sm font-semibold text-gray-300">
                Nueva contraseña
              </label>
              <input
                type="password"
                value={password}
                onChange={(event) => setPassword(event.target.value)}
                autoComplete="new-password"
                minLength={6}
                required
                className="w-full rounded-lg border border-white/10 bg-[#1b1b1b] px-4 py-3 text-white outline-none transition focus:border-[#e71921]"
              />
            </div>

            <div>
              <label className="mb-2 block text-sm font-semibold text-gray-300">
                Confirmar contraseña
              </label>
              <input
                type="password"
                value={confirmPassword}
                onChange={(event) => setConfirmPassword(event.target.value)}
                autoComplete="new-password"
                minLength={6}
                required
                className="w-full rounded-lg border border-white/10 bg-[#1b1b1b] px-4 py-3 text-white outline-none transition focus:border-[#e71921]"
              />
            </div>

            {error && <p className="text-sm text-red-400">{error}</p>}

            <button
              type="submit"
              disabled={saving}
              className="w-full rounded-lg bg-[#e71921] py-3 font-bold text-white transition hover:bg-[#ff2a33] disabled:cursor-not-allowed disabled:opacity-50"
            >
              {saving ? "Guardando..." : "Guardar contraseña nueva"}
            </button>
          </form>
        )}
      </div>
    </main>
  );
}
