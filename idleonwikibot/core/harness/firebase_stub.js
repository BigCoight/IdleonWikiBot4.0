// The Firebase SDK, as far as the host's `firebase.js` uses it, answered offline.
//
// `firebase.js` is the host app's bridge: `N.js` asks it for a value by name and
// it answers from the game's Firebase backend. Here it runs unchanged, and the
// SDK beneath it is this stand-in, so the game's own code decides which field
// of which document each getter returns.
//
// Firestore documents are answered from `documents` -- the decoded snapshot,
// keyed `collection/document` -- and nothing else. A document the snapshot does
// not hold is never answered: its `get()` stays pending and its `onSnapshot`
// never fires, which is what a client sees before the server replies, so every
// getter over it keeps the default `firebase.js` starts with. The Realtime
// Database, callable functions and every write are the same: recorded in
// `reached`, never answered.
//
// The signed-in user is a fixed uid. Every read keyed by it is per-player and
// unanswered, so the uid reaches nothing.

"use strict";

const UID = "harness";

function build(documents) {
  const reached = new Set();

  function reference(path) {
    return new Proxy(function () {}, {
      get(target, property) {
        if (typeof property === "symbol" || property === "then") return undefined;
        if (property === "key") return path.split("/").pop();
        if (property === "child") return (name) => reference(path + "/" + name);
        if (property === "push") return () => reference(path + "/(pushed)");
        if (property === "once") {
          return () => {
            reached.add("database:" + path);
            return new Promise(() => {});
          };
        }
        if (property === "on") {
          return () => {
            reached.add("database:" + path);
            return reference(path);
          };
        }
        if (property === "set" || property === "remove") {
          return () => {
            reached.add("write:" + path);
            return new Promise(() => {});
          };
        }
        // orderByChild, startAt, limitToLast, off: a narrowed or detached
        // reference to the same path.
        return () => reference(path);
      },
    });
  }

  function document(collection, name) {
    const path = collection + "/" + name;
    const held = Object.prototype.hasOwnProperty.call(documents, path);
    const snapshot = { exists: held, data: () => (held ? documents[path] : undefined) };
    return {
      get() {
        reached.add("firestore:" + path);
        return held ? Promise.resolve(snapshot) : new Promise(() => {});
      },
      onSnapshot(callback) {
        reached.add("firestore:" + path);
        if (held) callback(snapshot);
        return () => {};
      },
      set() {
        reached.add("write:" + path);
        return new Promise(() => {});
      },
    };
  }

  const apps = [];
  const firebase = {
    apps,
    initializeApp() {
      apps.push({});
      return {};
    },
    auth: Object.assign(
      () => ({
        currentUser: { uid: UID },
        onAuthStateChanged: () => () => {},
        signOut: () => new Promise(() => {}),
        useDeviceLanguage() {},
      }),
      {}
    ),
    functions: () => ({
      httpsCallable: (name) => () => {
        reached.add("callable:" + name);
        return new Promise(() => {});
      },
    }),
    database: Object.assign(() => ({ ref: () => reference("") }), {
      ServerValue: { TIMESTAMP: 0 },
    }),
    firestore: () => ({
      collection: (collection) => ({ doc: (name) => document(collection, name) }),
    }),
    analytics() {},
  };
  return { firebase, reached };
}

// The host app's own window functions `firebase.js` calls on the way to signing
// in. None of them answers anything.
const HOST = ["certAutoSignIn", "certSignOut", "setRich", "cancelSignIn", "uiDone", "uiShown"];

module.exports = { build, HOST, UID };
