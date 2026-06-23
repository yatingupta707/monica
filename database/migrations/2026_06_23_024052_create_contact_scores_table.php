<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    /**
     * Run the migrations.
     */
    public function up(): void
{
    Schema::create('contact_scores', function (Blueprint $table) {
        $table->id();
        $table->unsignedBigInteger('contact_id');
        $table->float('frequency_score')->nullable();
        $table->float('recency_score')->nullable();
        $table->float('final_score')->nullable();
        $table->timestamps();

        $table->foreign('contact_id')->references('id')->on('contacts')->onDelete('cascade');
    });
}

    /**
     * Reverse the migrations.
     */
    public function down(): void
    {
        Schema::dropIfExists('contact_scores');
    }
};
