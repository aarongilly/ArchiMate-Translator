# ArchiMate-Translator
A tool to translate ArchiMate models to plain English.

I'm not sure how this should work yet, but I do have a general idea.

```mermaid
flowchart TD
a(ArchiMate Exchange Model.xml)
b(archimate-translator.py)
c(Plain Text Description.md)
a-->b-->c
```

# Why

I want to learn, *really learn*, ArchiMate... beyond ~2 view models. I think building an ArchiMate-to-English translator would be a stellar learning project to help me grapple with "what *can* you say with this language?"

## Why *now*? 

ArchiMate 4.0 just dropped. I probably need to wait on the revised ArchiMate Exchange Specification to develop anything "robust", but I can start doing the basics.

# Features

Dunno yet!

## Exploration

Take a simple statement:

![example triple image](/images/simple_triple.png)

What's being said there:
- There exists a *Business Actor* named `Aaron Gillespie`
- There exists a *Business Role* named `Translator Developer`
- Actor `Aaron Gillespie` is `assigned to` the role of `Translator Developer`

Relevant baseline knowledge: *(From the ArchiMate 4.0 Spec)*
- A business actor represents a business entity that is capable of performing behavior.
- A role represents the position or purpose that a business actor, application component, node, device, system software, equipment, facility, or a collaboration has in performing specific behavior.
- An assignment relationship represents the allocation of responsibility, performance of behavior, storage, or execution.

So in total it says a *lot*, but what does it "mean" in English? 

> There's an actor named Aaron Gillespie who functions as a Translator Developer.