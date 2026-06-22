<?php

namespace App\Console\Commands;

use Illuminate\Console\Command;
use App\Models\User;
use Carbon\Carbon;

class SendWeeklyReminder extends Command
{
    protected $signature = 'reminders:send-weekly';
    protected $description = 'Send weekly birthday reminders to all users';

    public function handle()
    {
        $users = User::all();

        foreach ($users as $user) {
            $contacts = $user->contacts()
                ->get()
                ->filter(function ($contact) {
                    if (!$contact->birthday_at) return false;
                    $birthday = Carbon::parse($contact->birthday_at);
                    $next = $birthday->copy()->year(now()->year);
                    return $next->between(now(), now()->addDays(7));
                });

            foreach ($contacts as $contact) {
                $this->info("Reminder sent to {$user->email} for {$contact->name}'s birthday on {$contact->birthday_at}");
            }
        }

        $this->info('Weekly reminders processed.');
    }
}